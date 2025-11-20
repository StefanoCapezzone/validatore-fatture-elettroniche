# Guida a uv - Python Package Manager Ultra-veloce

## Cos'è uv?

**uv** è un package manager e project manager per Python estremamente veloce, scritto in Rust. È progettato come un drop-in replacement per pip, pip-tools, pipx, poetry, pyenv e virtualenv, ma con prestazioni significativamente superiori.

## Perché uv?

### Vantaggi rispetto a pip/venv tradizionali

| Caratteristica | pip + venv | uv |
|----------------|------------|-----|
| **Velocità installazione** | ~45s | ~0.5s (fino a 100x più veloce) |
| **Gestione dipendenze** | Manuale (requirements.txt) | Automatica (pyproject.toml) |
| **Risoluzione conflitti** | Limitata | Avanzata |
| **Creazione virtual env** | Comando separato | Automatica |
| **Lock file** | No (o pip-tools) | Sì, integrato |
| **Cross-platform** | Problemi occasionali | Eccellente |
| **Cache globale** | No | Sì |

### Caratteristiche principali

1. **Velocità**: Scritto in Rust, è 10-100x più veloce di pip
2. **Gestione unificata**: Un solo tool per tutto (dipendenze, venv, lock file)
3. **Compatibilità**: Usa pyproject.toml (standard PEP 621)
4. **Cache intelligente**: Riusa i pacchetti già scaricati
5. **Risoluzione dipendenze**: Algoritmo avanzato per evitare conflitti
6. **Zero configurazione**: Funziona out-of-the-box

## Installazione di uv

### macOS e Linux
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Windows
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Con pip (se già installato)
```bash
pip install uv
```

### Verifica installazione
```bash
uv --version
```

## Comandi Fondamentali

### 1. Inizializzare un nuovo progetto
```bash
# Crea un nuovo progetto con struttura completa
uv init nome-progetto

# O inizializza nella directory corrente
uv init
```

Questo crea:
- `pyproject.toml` (configurazione progetto)
- `.python-version` (versione Python)
- `.gitignore` (file git)
- `README.md`
- Struttura base del package

### 2. Installare dipendenze
```bash
# Installa tutte le dipendenze dal pyproject.toml
uv sync

# Equivalente a: creare venv + installare dipendenze + creare lock file
```

### 3. Aggiungere dipendenze
```bash
# Aggiunge una dipendenza e la installa
uv add requests

# Aggiunge dipendenza di sviluppo
uv add --dev pytest

# Aggiunge con vincolo di versione
uv add "django>=4.0,<5.0"
```

### 4. Rimuovere dipendenze
```bash
uv remove requests
```

### 5. Eseguire comandi nel virtual environment
```bash
# Esegue uno script Python
uv run python script.py

# Esegue un comando installato
uv run pytest

# Esegue il package (se configurato in pyproject.toml)
uv run nome-comando
```

### 6. Aggiornare dipendenze
```bash
# Aggiorna tutte le dipendenze
uv sync --upgrade

# Aggiorna una specifica dipendenza
uv add --upgrade requests
```

### 7. Gestione Python
```bash
# Installa una versione Python specifica
uv python install 3.12

# Lista versioni Python disponibili
uv python list

# Usa una versione specifica per il progetto
uv python pin 3.12
```

## Confronto con Workflow Tradizionali

### Workflow tradizionale (pip + venv)
```bash
# Creare ambiente virtuale
python -m venv .venv
source .venv/bin/activate  # o .venv\Scripts\activate su Windows

# Installare dipendenze
pip install -r requirements.txt

# Aggiungere nuova dipendenza
pip install requests
pip freeze > requirements.txt  # Aggiornare manualmente

# Eseguire script
python script.py

# Disattivare
deactivate
```

### Workflow con uv
```bash
# Tutto in automatico
uv sync

# Aggiungere dipendenza (aggiorna automaticamente pyproject.toml)
uv add requests

# Eseguire script (gestisce automaticamente il venv)
uv run python script.py

# Non serve attivare/disattivare!
```

## File Importanti

### pyproject.toml
Il file di configurazione centrale del progetto (standard PEP 621):

```toml
[project]
name = "mio-progetto"
version = "0.1.0"
description = "Descrizione del progetto"
requires-python = ">=3.12"
dependencies = [
    "requests>=2.31.0",
    "lxml>=5.0.0",
]

[project.scripts]
mio-comando = "mio_progetto.main:main"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

### uv.lock
File di lock generato automaticamente che "congela" le versioni esatte delle dipendenze. **Non modificare manualmente!** Committarlo in git per garantire build riproducibili.

### .python-version
Specifica la versione Python del progetto. uv la usa automaticamente.

## Best Practices

### 1. Committare in Git
```bash
# Committare sempre
git add pyproject.toml
git add uv.lock
git add .python-version

# Non committare
echo ".venv/" >> .gitignore
echo "__pycache__/" >> .gitignore
```

### 2. Setup su nuova macchina
```bash
# Clone repository
git clone <repo-url>
cd <repo>

# Una sola riga per essere operativi!
uv sync
```

### 3. Continuous Integration
```yaml
# GitHub Actions esempio
- name: Install uv
  run: curl -LsSf https://astral.sh/uv/install.sh | sh

- name: Install dependencies
  run: uv sync

- name: Run tests
  run: uv run pytest
```

## Risoluzione Problemi Comuni

### "Command not found: uv"
Aggiungi uv al PATH:
```bash
# macOS/Linux
echo 'export PATH="$HOME/.cargo/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

### Cambiare versione Python
```bash
uv python install 3.11
uv python pin 3.11
uv sync
```

### Conflitti dipendenze
uv li risolve automaticamente. Se ci sono conflitti irrisolvibili, lo segnala chiaramente:
```bash
uv add libreria-problematica
# uv mostrerà il conflitto e suggerimenti
```

### Virtual environment corrotto
```bash
# Rimuovi e ricrea
rm -rf .venv
uv sync
```

## Migrazione da pip a uv

### Da requirements.txt
```bash
# Importa le dipendenze
cat requirements.txt | xargs uv add

# O manualmente aggiungi in pyproject.toml e poi
uv sync
```

### Da Poetry
uv usa lo stesso formato (pyproject.toml), quindi spesso basta:
```bash
uv sync
```

## Comandi Utili Extra

```bash
# Mostra info progetto
uv tree  # Albero dipendenze

# Pulisce cache
uv cache clean

# Verifica dipendenze
uv pip check

# Esporta requirements.txt (se necessario per compatibilità)
uv pip freeze > requirements.txt

# Crea virtual environment senza installare
uv venv
```

## Link Utili

- **Documentazione ufficiale**: https://docs.astral.sh/uv/
- **GitHub**: https://github.com/astral-sh/uv
- **Changelog**: https://github.com/astral-sh/uv/releases

## Domande Frequenti

**Q: uv sostituisce conda?**
A: No completamente. uv è ottimo per progetti Python puri, ma conda è meglio per data science con dipendenze non-Python (come CUDA).

**Q: Posso usare uv con Docker?**
A: Sì! Aggiungilo al Dockerfile come primo step.

**Q: uv è stabile?**
A: Sì, è production-ready e usato da molte aziende.

**Q: Devo sapere Rust?**
A: No! È completamente trasparente. uv è solo molto veloce grazie a Rust.

**Q: Funziona offline?**
A: Sì, se i pacchetti sono in cache.
