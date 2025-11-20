# Validatore Fatture Elettroniche

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![uv](https://img.shields.io/badge/uv-package%20manager-green.svg)](https://github.com/astral-sh/uv)

Utility Python professionale per la validazione di file XML delle fatture elettroniche italiane secondo lo standard dell'Agenzia delle Entrate (versione 1.9).

## Caratteristiche

- Validazione XML contro gli schemi XSD ufficiali (VFPR12 e VFSM10)
- Interfaccia grafica moderna con PyQt6 (finestra 1400x1000)
- Modalita CLI per automazione e script
- **Estrazione completa** di tutti i campi valorizzati della fattura
- **Decodifica automatica** di tutti i codici (TD01, RF01, MP01, TP02, ecc.)
- Performance elevate grazie a uv (10-100x piu veloce di pip)
- Supporto per fatture ordinarie e semplificate
- Cross-platform: Windows, macOS, Linux

## Documentazione per Developer

- **[Guida Onboarding](docs/ONBOARDING.md)** - Start veloce per nuovi developer (LEGGI PRIMA!)
- **[Guida uv](docs/guida-uv.md)** - Guida completa al package manager uv
- **[Specifiche Tecniche v1.9](https://www.agenziaentrate.gov.it/portale/specifiche-tecniche-versione-1.9)** - Standard ufficiale

## Quick Start

### Prerequisiti

- **Python 3.12+**
- **uv** (package manager ultra-veloce)

**Installare uv:**
```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Verifica
uv --version
```

**Nuovo a uv?** Leggi la [guida completa](docs/guida-uv.md) per capire i vantaggi e i comandi base.

### Installazione Progetto

```bash
# 1. Clona repository
git clone https://github.com/StefanoCapezzone/validatore-fatture-elettroniche.git
cd validatore-fatture-elettroniche

# 2. Installa dipendenze (crea automaticamente virtual env)
uv sync

# Fatto! Sei operativo in ~5 secondi
```

**Non serve attivare manualmente il virtual environment!** uv lo gestisce automaticamente.

### Primo Test

```bash
# Modalita GUI (interfaccia grafica)
uv run validatore-fatture

# Modalita CLI (linea di comando)
uv run validatore-fatture --cli esempio_fattura.xml
```

## Utilizzo

### Modalita GUI (Interfaccia Grafica)

```bash
uv run validatore-fatture
```

oppure:

```bash
uv run python main.py
```

**Funzionalita GUI:**
- Selezione file XML tramite dialogo
- Visualizzazione dettagliata di TUTTI i campi valorizzati
- Decodifica automatica dei codici (TD01 → "Fattura", ecc.)
- Validazione XSD con messaggi di errore dettagliati
- Finestra ottimizzata (1400x1000) per leggibilita

### Modalita CLI (Linea di Comando)

```bash
# Valida una fattura
uv run validatore-fatture --cli path/to/fattura.xml

# Con schema XSD personalizzati
uv run validatore-fatture --cli fattura.xml --schema-dir /path/to/schemas

# Aiuto
uv run validatore-fatture --help
```

**Output CLI:**
- Informazioni complete della fattura organizzate per sezioni
- Tutti i codici decodificati in chiaro
- Risultato validazione XSD con dettagli errori

## Struttura del Progetto

```
validatore-fatture/
├── validatore_fatture/              # Package principale
│   ├── __init__.py
│   ├── main.py                      # Entry point applicazione
│   ├── validator.py                 # Logica validazione XML/XSD
│   ├── codici.py                    # Dizionari decodifica codici
│   ├── schemas/                     # Schema XSD ufficiali
│   │   ├── Schema_VFPR12.xsd       # Fatture ordinarie (v1.2)
│   │   ├── Schema_VFSM10.xsd       # Fatture semplificate (v1.0)
│   │   └── xmldsig-core-schema.xsd # Schema firme digitali
│   └── ui/
│       ├── __init__.py
│       └── main_window.py           # Interfaccia grafica PyQt6
├── docs/                            # Documentazione developer
│   ├── ONBOARDING.md                # Guida onboarding team
│   └── guida-uv.md                  # Guida completa uv
├── download_schemas.py              # Script download XSD aggiornati
├── esempio_fattura.xml              # Fattura di esempio per test
├── main.py                          # Script di avvio alternativo
├── pyproject.toml                   # Configurazione progetto + dipendenze
├── uv.lock                          # Lock file versioni esatte
├── .python-version                  # Versione Python progetto
└── README.md                        # Questa guida
```

## Schema XSD Supportati

- **Schema_VFPR12.xsd**: Fatture elettroniche ordinarie verso privati (v1.2.x)
- **Schema_VFSM10.xsd**: Fatture elettroniche semplificate (v1.0)
- **xmldsig-core-schema.xsd**: Schema XML Digital Signature

Gli schema sono inclusi nel progetto e aggiornati alla versione 1.9 delle specifiche tecniche.

### Aggiornare gli Schema XSD

Se l'Agenzia delle Entrate rilascia nuovi schema:

```bash
uv run python download_schemas.py
```

## Codici Decodificati

Il validatore decodifica automaticamente tutti i codici standard:

| Codice | Tipo | Descrizione |
|--------|------|-------------|
| TD01-TD29 | Tipo documento | Fattura, Nota credito, Parcella, ecc. |
| RF01-RF20 | Regime fiscale | Ordinario, Forfettario, Agricoltura, ecc. |
| MP01-MP23 | Modalita pagamento | Contanti, Bonifico, Carta, PagoPA, ecc. |
| TP01-TP03 | Condizioni pagamento | Rate, Completo, Anticipo |
| N1-N7 | Natura IVA | Esente, Non imponibile, Inversione contabile, ecc. |

**Esempio output:**
```
Tipo documento: TD01 - Fattura
Regime fiscale: RF01 - Regime ordinario
Modalita pagamento: MP05 - Bonifico
Condizioni pagamento: TP02 - Pagamento completo
```

## Workflow di Sviluppo

### Comandi Comuni

```bash
# Esegui applicazione
uv run validatore-fatture

# Aggiungi dipendenza
uv add nome-libreria

# Rimuovi dipendenza
uv remove nome-libreria

# Aggiorna dipendenze
uv sync --upgrade

# Esegui script Python
uv run python mio_script.py
```

**Importante:** Usa sempre `uv run` per eseguire comandi Python. Non serve attivare manualmente il virtual environment!

### Committare Modifiche

**Sempre committare:**
```bash
git add pyproject.toml uv.lock
```

**Mai committare:**
- `.venv/` (virtual environment)
- `__pycache__/` (cache Python)
- `*.pyc` (bytecode compilato)

## Onboarding Nuovi Developer

Se sei un nuovo membro del team:

1. Leggi la **[Guida Onboarding](docs/ONBOARDING.md)** - contiene tutto quello che ti serve
2. Leggi la **[Guida uv](docs/guida-uv.md)** - se non conosci uv
3. Esegui `uv sync` per installare tutto
4. Prova `uv run validatore-fatture` per testare
5. Leggi il codice in `validator.py` e `codici.py` per capire la logica

**Tempo stimato onboarding:** ~30 minuti

## Tecnologie Utilizzate

- **Python 3.12+** - Linguaggio principale
- **uv** - Package manager ultra-veloce (10-100x piu veloce di pip)
- **lxml** - Parsing e validazione XML/XSD
- **PyQt6** - Interfaccia grafica moderna
- **requests** - Download schema XSD

## Riferimenti

### Documentazione Ufficiale
- [Specifiche Tecniche v1.9 - Agenzia delle Entrate](https://www.agenziaentrate.gov.it/portale/specifiche-tecniche-versione-1.9)
- [Documentazione FatturaPA](https://www.fatturapa.gov.it/)
- [Documentazione uv](https://docs.astral.sh/uv/)

### Standard e Normative
- Versione schema: **1.9** (aggiornata al 31 gennaio 2025, in vigore dal 1 aprile 2025)
- Formato trasmissione: FPR12 (fatture ordinarie), FSM10 (fatture semplificate)
- Codici supportati: TD, RF, MP, TP, N (Natura IVA), TC (Casse previdenziali), RT (Ritenute)

## Troubleshooting

### "Command not found: uv"
Aggiungi uv al PATH:
```bash
export PATH="$HOME/.cargo/bin:$PATH"
```

### Virtual environment corrotto
```bash
rm -rf .venv
uv sync
```

### GUI non si apre
```bash
uv add --upgrade PyQt6
```

### Schema XSD non disponibile
```bash
uv run python download_schemas.py
```

Piu dettagli nella [Guida Onboarding](docs/ONBOARDING.md).

## Contribuire

Contributi benvenuti! Leggi [CONTRIBUTING.md](CONTRIBUTING.md) per le linee guida.

### Quick Contribute
1. Fork il repository
2. Crea branch: `git checkout -b feature/nome`
3. Commit: `git commit -am 'feat: aggiungi feature'`
4. Push: `git push origin feature/nome`
5. Crea Pull Request

## Licenza

MIT License - vedi [LICENSE](LICENSE)

## Note

Questo software e fornito "cosi com'e" senza garanzie di alcun tipo. Si consiglia di verificare sempre la validita delle fatture anche attraverso i canali ufficiali dell'Agenzia delle Entrate.

---

**Hai domande?** Leggi la [Guida Onboarding](docs/ONBOARDING.md) o la [Guida uv](docs/guida-uv.md).
