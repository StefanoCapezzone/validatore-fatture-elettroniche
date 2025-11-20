"""Entry point principale per il validatore di fatture elettroniche."""

import sys
import argparse
from pathlib import Path


def main():
    """Funzione principale."""
    parser = argparse.ArgumentParser(
        description="Validatore per fatture elettroniche italiane XML",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Esempi:
  validatore-fatture                    Avvia l'interfaccia grafica
  validatore-fatture --cli fattura.xml  Valida da linea di comando
        """
    )

    parser.add_argument(
        "--cli",
        metavar="FILE",
        type=Path,
        help="Modalità CLI: valida il file XML specificato e mostra il risultato"
    )

    parser.add_argument(
        "--schema-dir",
        metavar="DIR",
        type=Path,
        help="Directory contenente gli schema XSD (opzionale)"
    )

    args = parser.parse_args()

    if args.cli:
        # Modalità CLI
        run_cli(args.cli, args.schema_dir)
    else:
        # Modalità GUI
        run_gui()


def run_cli(xml_file: Path, schema_dir: Path = None):
    """
    Esegue la validazione in modalità CLI.

    Args:
        xml_file: Path del file XML da validare
        schema_dir: Directory degli schema XSD (opzionale)
    """
    from validatore_fatture.validator import FatturaValidator

    if not xml_file.exists():
        print(f"Errore: File non trovato: {xml_file}")
        sys.exit(1)

    print(f"Validazione di: {xml_file.name}")
    print("-" * 60)

    validator = FatturaValidator(schema_dir)

    # Mostra informazioni fattura
    print("\nInformazioni fattura:")
    info = validator.get_invoice_info(xml_file)
    if "error" in info:
        print(f"  Errore: {info['error']}")
    elif not info:
        print("  Nessuna informazione estratta dal file")
    else:
        # Mappa per nomi più leggibili
        labels = {
            "formato_trasmissione": "Formato trasmissione",
            "cedente_denominazione": "Cedente - Denominazione",
            "cedente_piva": "Cedente - P.IVA",
            "regime_fiscale": "Regime fiscale",
            "cessionario_denominazione": "Cessionario - Denominazione",
            "cessionario_piva": "Cessionario - P.IVA",
            "tipo_documento": "Tipo documento",
            "divisa": "Divisa",
            "data": "Data",
            "numero": "Numero",
            "importo_totale": "Importo totale",
            "numero_righe": "Numero righe",
            "riepilogo_iva": "Riepilogo IVA",
            "condizioni_pagamento": "Condizioni pagamento",
            "modalita_pagamento": "Modalità pagamento",
            "importo_pagamento": "Importo pagamento",
            "scadenza_pagamento": "Scadenza pagamento",
        }

        # Stampa organizzata per sezioni
        print("\n  === DOCUMENTO ===")
        for key in ["tipo_documento", "numero", "data", "formato_trasmissione"]:
            if key in info:
                print(f"  {labels.get(key, key)}: {info[key]}")

        if any(k in info for k in ["cedente_denominazione", "cedente_piva", "regime_fiscale"]):
            print("\n  === CEDENTE/PRESTATORE ===")
            for key in ["cedente_denominazione", "cedente_piva", "regime_fiscale"]:
                if key in info:
                    print(f"  {labels.get(key, key)}: {info[key]}")

        if any(k in info for k in ["cessionario_denominazione", "cessionario_piva"]):
            print("\n  === CESSIONARIO/COMMITTENTE ===")
            for key in ["cessionario_denominazione", "cessionario_piva"]:
                if key in info:
                    print(f"  {labels.get(key, key)}: {info[key]}")

        if any(k in info for k in ["importo_totale", "numero_righe", "riepilogo_iva"]):
            print("\n  === IMPORTI ===")
            for key in ["importo_totale", "numero_righe", "riepilogo_iva"]:
                if key in info:
                    print(f"  {labels.get(key, key)}: {info[key]}")

        if any(k in info for k in ["condizioni_pagamento", "modalita_pagamento", "importo_pagamento", "scadenza_pagamento"]):
            print("\n  === PAGAMENTO ===")
            for key in ["condizioni_pagamento", "modalita_pagamento", "importo_pagamento", "scadenza_pagamento"]:
                if key in info:
                    print(f"  {labels.get(key, key)}: {info[key]}")

    # Esegue validazione
    print("\nValidazione XSD:")
    is_valid, message = validator.validate_file(xml_file)

    if is_valid:
        print(f"  ✓ {message}")
        sys.exit(0)
    else:
        print(f"  ✗ {message}")
        sys.exit(1)


def run_gui():
    """Avvia l'interfaccia grafica."""
    try:
        from validatore_fatture.ui.main_window import run_gui as start_gui
        start_gui()
    except ImportError as e:
        print(f"Errore: impossibile avviare l'interfaccia grafica.")
        print(f"Dettagli: {e}")
        print("\nAssicurati che PyQt6 sia installato:")
        print("  uv pip install PyQt6")
        sys.exit(1)


if __name__ == "__main__":
    main()
