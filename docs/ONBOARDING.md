# Guida Onboarding - Validatore Fatture Elettroniche

Benvenuto nel team! Questa guida ti aiuterà a diventare operativo sul progetto in pochi minuti.

## 📋 Indice

1. [Prerequisiti](#prerequisiti)
2. [Setup Iniziale](#setup-iniziale)
3. [Struttura del Progetto](#struttura-del-progetto)
4. [Primo Avvio](#primo-avvio)
5. [Workflow di Sviluppo](#workflow-di-sviluppo)
6. [Testing](#testing)
7. [Troubleshooting](#troubleshooting)

---

## Prerequisiti

Prima di iniziare, assicurati di avere:

- **Python 3.12+** installato
- **Git** installato
- **uv** installato (vedi sotto)

### Installare uv (se non presente)

uv è il package manager che usiamo per questo progetto. È molto più veloce di pip e gestisce automaticamente virtual environment e dipendenze.

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows:**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Verifica installazione:**
```bash
uv --version
# Dovresti vedere: uv 0.6.x o superiore
```

📚 **Nuovo a uv?** Leggi la [Guida completa a uv](./guida-uv.md) per imparare i comandi base.

---

## Setup Iniziale

### 1. Clona il repository

```bash
git clone <url-repository>
cd validatore-fatture
```

### 2. Installa le dipendenze

```bash
uv sync
```

Questo comando:
- ✅ Crea automaticamente il virtual environment (`.venv/`)
- ✅ Installa tutte le dipendenze dal `pyproject.toml`
- ✅ Genera/aggiorna il file `uv.lock` con le versioni esatte
- ⚡ È molto veloce (~5 secondi invece di ~45)

**Non serve attivare manualmente il virtual environment!** uv lo fa automaticamente.

### 3. Verifica l'installazione

```bash
uv run validatore-fatture --help
```

Dovresti vedere l'help del comando.

---

## Struttura del Progetto

```
validatore-fatture/
├── validatore_fatture/              # Package principale
│   ├── __init__.py                  # Inizializzazione package
│   ├── main.py                      # Entry point applicazione
│   ├── validator.py                 # Logica validazione XML/XSD
│   ├── codici.py                    # Dizionari decodifica codici fatture
│   ├── schemas/                     # Schema XSD ufficiali
│   │   ├── Schema_VFPR12.xsd       # Fatture ordinarie
│   │   ├── Schema_VFSM10.xsd       # Fatture semplificate
│   │   └── xmldsig-core-schema.xsd # Schema firme digitali
│   └── ui/                          # Interfaccia grafica
│       ├── __init__.py
│       └── main_window.py           # Finestra principale PyQt6
├── docs/                            # Documentazione
│   ├── guida-uv.md                  # Guida completa a uv
│   └── ONBOARDING.md                # Questa guida
├── download_schemas.py              # Script download XSD aggiornati
├── esempio_fattura.xml              # Fattura di esempio per test
├── main.py                          # Script di avvio alternativo
├── pyproject.toml                   # Configurazione progetto + dipendenze
├── uv.lock                          # Lock file (versioni esatte)
├── .python-version                  # Versione Python del progetto
├── .gitignore                       # File da ignorare in git
└── README.md                        # Documentazione utente
```

### File chiave da conoscere

#### `pyproject.toml`
Configurazione centrale del progetto. Contiene:
- Metadati progetto (nome, versione, descrizione)
- Dipendenze Python
- Script/comandi eseguibili
- Configurazione build

#### `uv.lock`
Lock file che "congela" le versioni esatte di tutte le dipendenze. **Mai modificare manualmente!** Viene rigenerato automaticamente da uv.

#### `validatore_fatture/validator.py`
Core del validatore. Contiene:
- Classe `FatturaValidator`: validazione XML contro XSD
- Metodo `validate_file()`: validazione fattura
- Metodo `get_invoice_info()`: estrazione informazioni

#### `validatore_fatture/codici.py`
Dizionari per decodificare tutti i codici delle fatture elettroniche (TD01, RF01, MP01, ecc.) in descrizioni leggibili.

#### `validatore_fatture/ui/main_window.py`
Interfaccia grafica PyQt6. Contiene:
- Classe `MainWindow`: finestra principale
- Logica UI: selezione file, visualizzazione info, validazione

---

## Primo Avvio

### Modalità GUI (Interfaccia Grafica)

```bash
uv run validatore-fatture
```

Si apre una finestra dove puoi:
1. Cliccare "Scegli File" per selezionare un XML
2. Vedere tutte le informazioni estratte e decodificate
3. Cliccare "Valida Fattura" per validazione XSD

**Prova subito:**
```bash
uv run validatore-fatture
# Nella GUI, scegli il file "esempio_fattura.xml"
```

### Modalità CLI (Linea di Comando)

```bash
uv run validatore-fatture --cli esempio_fattura.xml
```

Output:
- Tutte le informazioni della fattura (decodificate)
- Risultato validazione XSD

**Altre opzioni CLI:**
```bash
# Aiuto
uv run validatore-fatture --help

# Con schema XSD custom
uv run validatore-fatture --cli fattura.xml --schema-dir /path/to/schemas
```

---

## Workflow di Sviluppo

### 1. Lavorare sul codice

Tutti i comandi Python vanno eseguiti con `uv run`:

```bash
# Avvia l'applicazione
uv run python main.py

# Esegui uno script
uv run python mio_script.py

# Usa il comando installato
uv run validatore-fatture
```

**Perché `uv run`?**
- Non serve attivare/disattivare il virtual environment
- uv gestisce automaticamente il venv
- Più semplice e meno errori

### 2. Aggiungere dipendenze

```bash
# Aggiunge dipendenza e aggiorna pyproject.toml
uv add nome-libreria

# Esempio: aggiungere pandas
uv add pandas

# Dipendenza di sviluppo (test, linting)
uv add --dev pytest
```

### 3. Rimuovere dipendenze

```bash
uv remove nome-libreria
```

### 4. Aggiornare dipendenze

```bash
# Aggiorna tutte le dipendenze
uv sync --upgrade

# Aggiorna una specifica
uv add --upgrade requests
```

### 5. Committare in Git

**Sempre committare:**
```bash
git add pyproject.toml
git add uv.lock
```

**Mai committare:**
- `.venv/` (virtual environment)
- `__pycache__/` (cache Python)
- `*.pyc` (bytecode compilato)

(Già configurato in `.gitignore`)

---

## Testing

### Test manuali

1. **Test GUI:**
   ```bash
   uv run validatore-fatture
   # Carica esempio_fattura.xml
   # Verifica che mostri tutte le informazioni
   # Clicca "Valida Fattura" e verifica ✓
   ```

2. **Test CLI:**
   ```bash
   uv run validatore-fatture --cli esempio_fattura.xml
   # Verifica output dettagliato e validazione ✓
   ```

### Creare una fattura di test

```bash
# Usa esempio_fattura.xml come template
cp esempio_fattura.xml test_fattura.xml
# Modifica con il tuo editor
uv run validatore-fatture --cli test_fattura.xml
```

### Scaricare schema XSD aggiornati

Se l'Agenzia delle Entrate rilascia nuovi schema:

```bash
uv run python download_schemas.py
```

---

## Architettura del Codice

### Flusso validazione

```
1. main.py
   ↓
2. main_window.py (GUI) o run_cli() (CLI)
   ↓
3. FatturaValidator.validate_file()
   ↓
4. lxml: Parse XML + Valida contro XSD
   ↓
5. Ritorna (is_valid, message)
```

### Flusso estrazione informazioni

```
1. FatturaValidator.get_invoice_info()
   ↓
2. lxml: Parse XML ed estrai campi
   ↓
3. codici.py: Decodifica codici (TD01 → "Fattura")
   ↓
4. Ritorna dizionario con tutti i campi
```

### Namespace XML

⚠️ **Importante**: Le fatture elettroniche possono avere o non avere namespace XML. Il validatore gestisce entrambi i casi cercando elementi senza prefisso namespace.

---

## Task Comuni

### Aggiungere un nuovo campo da estrarre

1. **Trova il campo nell'XML**
   ```bash
   # Guarda la struttura
   cat esempio_fattura.xml
   ```

2. **Aggiungi estrazione in `validator.py`**
   ```python
   # In get_invoice_info()
   nuovo_campo = root.find(".//Path/Al/Campo")
   if nuovo_campo is not None:
       info["chiave_campo"] = nuovo_campo.text
   ```

3. **Aggiungi label in `main_window.py`**
   ```python
   # Nel dizionario labels
   "chiave_campo": "Nome Leggibile",
   ```

4. **Aggiungi anche in `main.py`** (per CLI)
   ```python
   # Nel dizionario labels della funzione run_cli
   "chiave_campo": "Nome Leggibile",
   ```

5. **Testa**
   ```bash
   uv run validatore-fatture --cli esempio_fattura.xml
   ```

### Aggiungere decodifica di un nuovo codice

1. **Aggiungi dizionario in `codici.py`**
   ```python
   NUOVO_TIPO = {
       "COD1": "Descrizione codice 1",
       "COD2": "Descrizione codice 2",
   }
   ```

2. **Aggiungi al metodo `decodifica_codice()`**
   ```python
   dizionari = {
       # ... esistenti ...
       "NuovoTipo": NUOVO_TIPO,
   }
   ```

3. **Usa in `validator.py`**
   ```python
   codice = elem.text
   info["campo"] = formatta_con_descrizione(
       codice, decodifica_codice("NuovoTipo", codice)
   )
   ```

### Modificare l'interfaccia grafica

L'interfaccia usa **PyQt6**. File: `validatore_fatture/ui/main_window.py`

Documentazione PyQt6: https://doc.qt.io/qtforpython-6/

```python
# Esempio: cambiare colore bottone
self.validate_button.setStyleSheet("""
    QPushButton {
        background-color: #4CAF50;
        color: white;
    }
""")
```

---

## Troubleshooting

### Problema: "Command not found: uv"

**Soluzione:** Aggiungi uv al PATH
```bash
# macOS/Linux
export PATH="$HOME/.cargo/bin:$PATH"
echo 'export PATH="$HOME/.cargo/bin:$PATH"' >> ~/.bashrc

# Windows: riavvia il terminale dopo installazione
```

### Problema: Virtual environment corrotto

**Soluzione:** Ricrea tutto
```bash
rm -rf .venv
uv sync
```

### Problema: "Schema XSD non disponibile"

**Soluzione:** Scarica gli schema
```bash
uv run python download_schemas.py
```

### Problema: GUI non si apre

**Soluzione:** Verifica PyQt6
```bash
uv run python -c "from PyQt6.QtWidgets import QApplication; print('OK')"
```

Se fallisce:
```bash
uv add --upgrade PyQt6
```

### Problema: Errore parsing XML

**Causa comune:** File XML malformato o namespace errato.

**Debug:**
```bash
uv run python -c "
from lxml import etree
tree = etree.parse('tuo_file.xml')
print('XML valido!')
"
```

### Problema: "Nessuna informazione estratta"

**Causa:** Namespace o struttura XML diversa da quella prevista.

**Debug:**
```bash
uv run python -c "
from lxml import etree
tree = etree.parse('tuo_file.xml')
root = tree.getroot()
print('Root tag:', root.tag)
for child in root:
    print('Child:', child.tag)
"
```

---

## Best Practices

### ✅ DO

- Usa sempre `uv run` per eseguire comandi Python
- Committa `pyproject.toml` e `uv.lock` insieme
- Testa sia GUI che CLI dopo modifiche
- Aggiungi docstring alle funzioni nuove
- Usa type hints dove possibile
- Mantieni `codici.py` aggiornato con nuovi codici fiscali

### ❌ DON'T

- Non attivare manualmente il virtual environment
- Non modificare `uv.lock` manualmente
- Non committare `.venv/` o `__pycache__/`
- Non usare `pip` direttamente (usa `uv add`)
- Non ignorare errori di validazione XSD

---

## Risorse Utili

### Documentazione Progetto
- [README.md](../README.md) - Documentazione utente
- [guida-uv.md](./guida-uv.md) - Guida completa a uv

### Standard Fatturazione Elettronica
- [Specifiche Tecniche v1.9](https://www.agenziaentrate.gov.it/portale/specifiche-tecniche-versione-1.9)
- [Documentazione FatturaPA](https://www.fatturapa.gov.it/)

### Tecnologie Usate
- [Python 3.12+](https://docs.python.org/3.12/)
- [lxml](https://lxml.de/) - Parsing e validazione XML
- [PyQt6](https://doc.qt.io/qtforpython-6/) - Interfaccia grafica
- [uv](https://docs.astral.sh/uv/) - Package manager

---

## Contatti e Supporto

**Hai domande?**
- Consulta questa guida e la [guida uv](./guida-uv.md)
- Chiedi al team su Slack/Teams
- Apri una issue su GitHub (se applicabile)

**Trovato un bug?**
- Verifica con `uv sync` di avere le ultime dipendenze
- Prova a riprodurre con `esempio_fattura.xml`
- Documenta i passi per riprodurre
- Apri una issue con dettagli

---

## Prossimi Passi

Ora sei pronto! Ecco cosa fare:

1. ✅ Installa uv se non l'hai fatto
2. ✅ Clona il repository
3. ✅ Esegui `uv sync`
4. ✅ Prova `uv run validatore-fatture`
5. ✅ Carica `esempio_fattura.xml` e valida
6. ✅ Leggi `validator.py` e `codici.py` per capire la logica
7. ✅ Fai una piccola modifica di prova
8. ✅ Committa la tua prima feature!

**Benvenuto nel team! 🎉**
