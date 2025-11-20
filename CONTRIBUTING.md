# Contribuire al Validatore Fatture Elettroniche

Grazie per l'interesse nel contribuire a questo progetto! Ogni contributo e benvenuto.

## Come Contribuire

### 1. Setup Iniziale

```bash
# Fork il repository su GitHub
# Clone il tuo fork
git clone https://github.com/TUO-USERNAME/validatore-fatture-elettroniche.git
cd validatore-fatture-elettroniche

# Installa uv se non ce l'hai
curl -LsSf https://astral.sh/uv/install.sh | sh  # macOS/Linux

# Installa dipendenze
uv sync
```

### 2. Crea un Branch

```bash
git checkout -b feature/nome-feature
# oppure
git checkout -b fix/nome-bug
```

### 3. Fai le Modifiche

- Leggi [docs/ONBOARDING.md](docs/ONBOARDING.md) per capire la struttura del progetto
- Mantieni lo stile di codice consistente
- Aggiungi commenti dove necessario
- Testa le tue modifiche

### 4. Testa

```bash
# Test GUI
uv run validatore-fatture

# Test CLI
uv run validatore-fatture --cli esempio_fattura.xml

# Assicurati che entrambi funzionino!
```

### 5. Commit

Usa commit message chiari e descrittivi:

```bash
git add .
git commit -m "feat: aggiungi supporto per nuovo campo X"
# oppure
git commit -m "fix: correggi parsing namespace XML"
```

**Formato commit message:**
- `feat:` - nuova funzionalita
- `fix:` - correzione bug
- `docs:` - modifiche documentazione
- `refactor:` - refactoring codice
- `test:` - aggiunta test
- `chore:` - task manutenzione

### 6. Push e Pull Request

```bash
git push origin feature/nome-feature
```

Poi apri una Pull Request su GitHub con:
- Descrizione chiara delle modifiche
- Motivazione del cambiamento
- Screenshot (se modifiche UI)
- Test effettuati

## Aree di Contributo

### Facili (per iniziare)
- Miglioramenti documentazione
- Correzioni typo
- Aggiunta nuovi codici in `codici.py`
- Miglioramenti UI/UX

### Medie
- Aggiunta nuovi campi da estrarre
- Miglioramenti validazione
- Gestione errori

### Avanzate
- Supporto nuove versioni schema XSD
- Ottimizzazioni performance
- Supporto batch processing
- Export risultati (PDF, JSON)

## Linee Guida Codice

### Style Guide
- Usa **4 spazi** per indentazione (no tab)
- **Type hints** dove possibile
- **Docstring** per funzioni pubbliche
- Nomi variabili **descrittivi** (no `x`, `tmp`, ecc.)
- Massimo **120 caratteri** per riga

### Esempio Buono
```python
def get_invoice_number(xml_path: Path) -> Optional[str]:
    """
    Estrae il numero della fattura dal file XML.

    Args:
        xml_path: Percorso del file XML

    Returns:
        Numero fattura o None se non trovato
    """
    tree = etree.parse(str(xml_path))
    numero = tree.find(".//Numero")
    return numero.text if numero is not None else None
```

### Decodifica Codici

Quando aggiungi nuovi codici in `codici.py`:

```python
# Sempre con descrizioni complete
NUOVO_CODICE = {
    "COD01": "Descrizione chiara e completa",
    "COD02": "Altra descrizione esplicativa",
    # ...
}
```

## Test

Anche se non abbiamo test automatici (per ora), testa manualmente:

1. **GUI**: Carica `esempio_fattura.xml` e verifica che tutto funzioni
2. **CLI**: `uv run validatore-fatture --cli esempio_fattura.xml`
3. **Con fatture reali**: Se possibile, testa con fatture vere (anonimizzate)

## Documentazione

Se modifichi funzionalita esistenti:
- Aggiorna [README.md](README.md)
- Aggiorna [docs/ONBOARDING.md](docs/ONBOARDING.md) se necessario
- Aggiungi esempi

## Domande?

- Apri una **Issue** su GitHub
- Leggi [docs/ONBOARDING.md](docs/ONBOARDING.md)
- Leggi [docs/guida-uv.md](docs/guida-uv.md)

## Licenza

Contribuendo a questo progetto, accetti che i tuoi contributi siano rilasciati sotto la licenza MIT.

---

**Grazie per contribuire!** 🎉
