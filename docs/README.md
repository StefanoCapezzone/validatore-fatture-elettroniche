# Documentazione Validatore Fatture Elettroniche

Indice completo della documentazione per sviluppatori.

## Guide per Developer

### [Guida Onboarding](ONBOARDING.md)
**Leggi questa guida per prima se sei nuovo nel team!**

Contiene:
- Setup iniziale del progetto
- Struttura del codice
- Primo avvio e test
- Workflow di sviluppo quotidiano
- Task comuni (aggiungere campi, decodificare codici)
- Troubleshooting
- Best practices

**Tempo stimato:** 30 minuti

### [Guida uv](guida-uv.md)
**Guida completa al package manager uv**

Contiene:
- Cos'e uv e perche lo usiamo
- Vantaggi rispetto a pip/venv tradizionali
- Installazione di uv
- Comandi fondamentali
- Confronto workflow (pip vs uv)
- File importanti (pyproject.toml, uv.lock)
- Best practices
- Risoluzione problemi comuni
- Migrazione da pip a uv

**Tempo stimato:** 15 minuti (lettura completa) o 5 minuti (comandi base)

## Documentazione Utente

### [README Principale](../README.md)
Documentazione per gli utenti finali dell'applicazione:
- Caratteristiche del validatore
- Quick start
- Guida utilizzo (GUI e CLI)
- Struttura progetto
- Schema XSD supportati
- Codici decodificati

## Documentazione Esterna

### Standard Fatturazione Elettronica

- [Specifiche Tecniche v1.9 - Agenzia delle Entrate](https://www.agenziaentrate.gov.it/portale/specifiche-tecniche-versione-1.9)
  - Versione corrente: 1.9 (31 gennaio 2025, in vigore dal 1 aprile 2025)
  - Contiene: schema XSD, esempi fatture, documentazione tecnica

- [Documentazione FatturaPA](https://www.fatturapa.gov.it/)
  - Sito ufficiale per fatture verso PA
  - Guide e FAQ

### Tecnologie

- [Python 3.12 Documentation](https://docs.python.org/3.12/)
- [uv Documentation](https://docs.astral.sh/uv/)
- [lxml Documentation](https://lxml.de/)
- [PyQt6 Documentation](https://doc.qt.io/qtforpython-6/)

## Struttura Documentazione

```
docs/
├── README.md              # Questo file (indice documentazione)
├── ONBOARDING.md          # Guida onboarding completa
└── guida-uv.md            # Guida uv package manager
```

## Quick Links per Developer

### Setup Progetto
```bash
# Installa uv
curl -LsSf https://astral.sh/uv/install.sh | sh  # macOS/Linux

# Clone e setup
git clone <repo>
cd validatore-fatture
uv sync

# Test
uv run validatore-fatture --cli esempio_fattura.xml
```

### Comandi Frequenti
```bash
# Avvia GUI
uv run validatore-fatture

# Avvia CLI
uv run validatore-fatture --cli file.xml

# Aggiungi dipendenza
uv add nome-libreria

# Aggiorna dipendenze
uv sync --upgrade
```

### File da Modificare per Task Comuni

**Aggiungere campo da estrarre:**
1. `validatore_fatture/validator.py` → metodo `get_invoice_info()`
2. `validatore_fatture/ui/main_window.py` → dizionario `labels`
3. `validatore_fatture/main.py` → dizionario `labels` in `run_cli()`

**Aggiungere decodifica codice:**
1. `validatore_fatture/codici.py` → nuovo dizionario + aggiorna `decodifica_codice()`
2. `validatore_fatture/validator.py` → usa `decodifica_codice()` nell'estrazione

**Modificare UI:**
1. `validatore_fatture/ui/main_window.py` → classe `MainWindow`

## FAQ

**Q: Devo attivare il virtual environment?**
A: No! uv lo gestisce automaticamente quando usi `uv run`.

**Q: Come aggiorno una dipendenza?**
A: `uv add --upgrade nome-libreria` oppure `uv sync --upgrade` per tutte.

**Q: Dove trovo gli schema XSD ufficiali?**
A: Nella cartella `validatore_fatture/schemas/`. Aggiornali con `uv run python download_schemas.py`.

**Q: Come testo le modifiche?**
A: Usa `esempio_fattura.xml` con `uv run validatore-fatture --cli esempio_fattura.xml`.

**Q: Cosa committo in git?**
A: Sempre `pyproject.toml` e `uv.lock`. Mai `.venv/` o `__pycache__/`.

**Q: A chi chiedo aiuto?**
A: Consulta le guide, poi chiedi al team su Slack/Teams.

## Contribuire

Per contribuire al progetto:

1. Leggi [ONBOARDING.md](ONBOARDING.md)
2. Crea un branch: `git checkout -b feature/nome-feature`
3. Fai le tue modifiche
4. Testa: `uv run validatore-fatture --cli esempio_fattura.xml`
5. Committa: `git commit -am "Descrizione modifiche"`
6. Push: `git push origin feature/nome-feature`
7. Crea Pull Request

## Licenza

MIT License - vedi [README principale](../README.md)

---

**Inizia da qui:** [Guida Onboarding](ONBOARDING.md)
