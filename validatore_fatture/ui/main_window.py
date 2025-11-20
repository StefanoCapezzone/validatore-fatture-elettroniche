"""Interfaccia grafica principale per il validatore di fatture."""

import sys
from pathlib import Path
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QTextEdit,
    QFileDialog,
    QGroupBox,
    QMessageBox,
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont, QIcon

from validatore_fatture.validator import FatturaValidator


class ValidationThread(QThread):
    """Thread per eseguire la validazione senza bloccare l'UI."""

    finished = pyqtSignal(bool, str)

    def __init__(self, validator: FatturaValidator, file_path: Path):
        super().__init__()
        self.validator = validator
        self.file_path = file_path

    def run(self):
        """Esegue la validazione."""
        is_valid, message = self.validator.validate_file(self.file_path)
        self.finished.emit(is_valid, message)


class MainWindow(QMainWindow):
    """Finestra principale dell'applicazione."""

    def __init__(self):
        super().__init__()
        self.validator = FatturaValidator()
        self.current_file = None
        self.validation_thread = None

        self.init_ui()

    def init_ui(self):
        """Inizializza l'interfaccia utente."""
        self.setWindowTitle("Validatore Fatture Elettroniche")
        self.setMinimumSize(1200, 900)
        self.resize(1400, 1000)

        # Widget centrale
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Layout principale
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Titolo
        title_label = QLabel("Validatore Fatture Elettroniche Italiane")
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(title_label)

        # Sottotitolo
        subtitle_label = QLabel("Standard Agenzia delle Entrate - Versione 1.9")
        subtitle_font = QFont()
        subtitle_font.setPointSize(10)
        subtitle_label.setFont(subtitle_font)
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle_label.setStyleSheet("color: #666;")
        main_layout.addWidget(subtitle_label)

        # Gruppo selezione file
        file_group = QGroupBox("Selezione File XML")
        file_layout = QHBoxLayout()

        self.file_label = QLabel("Nessun file selezionato")
        self.file_label.setStyleSheet("padding: 5px; background-color: #f0f0f0; border-radius: 3px;")
        file_layout.addWidget(self.file_label, 1)

        self.select_button = QPushButton("Scegli File")
        self.select_button.setMinimumHeight(35)
        self.select_button.clicked.connect(self.select_file)
        file_layout.addWidget(self.select_button)

        file_group.setLayout(file_layout)
        main_layout.addWidget(file_group)

        # Gruppo informazioni fattura
        info_group = QGroupBox("Informazioni Fattura")
        info_layout = QVBoxLayout()

        self.info_text = QTextEdit()
        self.info_text.setReadOnly(True)
        self.info_text.setMinimumHeight(400)
        self.info_text.setPlaceholderText("Le informazioni della fattura verranno visualizzate qui...")
        font = self.info_text.font()
        font.setPointSize(11)
        self.info_text.setFont(font)
        info_layout.addWidget(self.info_text)

        info_group.setLayout(info_layout)
        main_layout.addWidget(info_group)

        # Bottone validazione
        self.validate_button = QPushButton("Valida Fattura")
        self.validate_button.setMinimumHeight(45)
        self.validate_button.setEnabled(False)
        self.validate_button.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:disabled {
                background-color: #cccccc;
            }
        """)
        self.validate_button.clicked.connect(self.validate_file)
        main_layout.addWidget(self.validate_button)

        # Gruppo risultati validazione
        results_group = QGroupBox("Risultati Validazione")
        results_layout = QVBoxLayout()

        self.results_text = QTextEdit()
        self.results_text.setReadOnly(True)
        self.results_text.setPlaceholderText("I risultati della validazione verranno visualizzati qui...")
        results_layout.addWidget(self.results_text)

        results_group.setLayout(results_layout)
        main_layout.addWidget(results_group)

        # Status bar
        self.statusBar().showMessage("Pronto")

    def select_file(self):
        """Apre un dialogo per selezionare il file XML."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Seleziona File XML Fattura",
            "",
            "File XML (*.xml);;Tutti i file (*.*)"
        )

        if file_path:
            self.current_file = Path(file_path)
            self.file_label.setText(self.current_file.name)
            self.validate_button.setEnabled(True)
            self.statusBar().showMessage(f"File selezionato: {self.current_file.name}")

            # Mostra informazioni fattura
            self.show_invoice_info()

    def show_invoice_info(self):
        """Mostra TUTTE le informazioni estratte dalla fattura."""
        if not self.current_file:
            return

        info = self.validator.get_invoice_info(self.current_file)

        if "error" in info:
            self.info_text.setPlainText(f"Errore lettura file: {info['error']}")
            return

        # Mappa per nomi leggibili
        labels = {
            # Trasmissione
            "trasmittente_paese": "Trasmittente - Paese",
            "trasmittente_codice": "Trasmittente - Codice",
            "progressivo_invio": "Progressivo invio",
            "formato_trasmissione": "Formato trasmissione",
            "codice_destinatario": "Codice destinatario",
            "pec_destinatario": "PEC destinatario",
            # Cedente
            "cedente_piva_paese": "Cedente - Paese P.IVA",
            "cedente_piva": "Cedente - P.IVA",
            "cedente_codice_fiscale": "Cedente - Codice Fiscale",
            "cedente_denominazione": "Cedente - Denominazione",
            "cedente_nome": "Cedente - Nome",
            "cedente_cognome": "Cedente - Cognome",
            "regime_fiscale": "Cedente - Regime fiscale",
            "cedente_indirizzo": "Cedente - Indirizzo",
            "cedente_cap": "Cedente - CAP",
            "cedente_comune": "Cedente - Comune",
            "cedente_provincia": "Cedente - Provincia",
            "cedente_nazione": "Cedente - Nazione",
            # Cessionario
            "cessionario_piva_paese": "Cessionario - Paese P.IVA",
            "cessionario_piva": "Cessionario - P.IVA",
            "cessionario_codice_fiscale": "Cessionario - Codice Fiscale",
            "cessionario_denominazione": "Cessionario - Denominazione",
            "cessionario_nome": "Cessionario - Nome",
            "cessionario_cognome": "Cessionario - Cognome",
            "cessionario_indirizzo": "Cessionario - Indirizzo",
            "cessionario_cap": "Cessionario - CAP",
            "cessionario_comune": "Cessionario - Comune",
            "cessionario_provincia": "Cessionario - Provincia",
            "cessionario_nazione": "Cessionario - Nazione",
            # Documento
            "tipo_documento": "Tipo documento",
            "divisa": "Divisa",
            "data": "Data",
            "numero": "Numero",
            "importo_totale": "Importo totale",
            "causale": "Causale",
            "art73": "Art. 73 DPR 633/72",
            # Beni/Servizi
            "numero_righe": "Numero righe",
            "riepilogo_iva": "Riepilogo IVA",
            # Pagamento
            "condizioni_pagamento": "Condizioni pagamento",
            "modalita_pagamento": "Modalità pagamento",
            "importo_pagamento": "Importo pagamento",
            "scadenza_pagamento": "Scadenza pagamento",
            "iban": "IBAN",
            "bic": "BIC/SWIFT",
        }

        # Mostra TUTTI i campi trovati
        lines = []
        for key, value in info.items():
            label = labels.get(key, key.replace("_", " ").title())
            lines.append(f"{label}: {value}")

        if lines:
            self.info_text.setPlainText("\n".join(lines))
        else:
            self.info_text.setPlainText("Nessuna informazione estratta dal file")

    def validate_file(self):
        """Avvia la validazione del file."""
        if not self.current_file:
            return

        self.validate_button.setEnabled(False)
        self.select_button.setEnabled(False)
        self.results_text.setPlainText("Validazione in corso...")
        self.statusBar().showMessage("Validazione in corso...")

        # Avvia thread di validazione
        self.validation_thread = ValidationThread(self.validator, self.current_file)
        self.validation_thread.finished.connect(self.on_validation_finished)
        self.validation_thread.start()

    def on_validation_finished(self, is_valid: bool, message: str):
        """Gestisce il completamento della validazione."""
        self.validate_button.setEnabled(True)
        self.select_button.setEnabled(True)

        if is_valid:
            self.results_text.setStyleSheet("color: green;")
            self.results_text.setPlainText(f"✓ {message}")
            self.statusBar().showMessage("Validazione completata: VALIDA")
        else:
            self.results_text.setStyleSheet("color: red;")
            self.results_text.setPlainText(f"✗ {message}")
            self.statusBar().showMessage("Validazione completata: NON VALIDA")


def run_gui():
    """Avvia l'interfaccia grafica."""
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    window = MainWindow()
    window.show()

    sys.exit(app.exec())
