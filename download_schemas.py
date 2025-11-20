"""Script per scaricare gli schema XSD ufficiali dall'Agenzia delle Entrate."""

import requests
from pathlib import Path


def download_schemas():
    """Scarica gli schema XSD nella directory schemas del package."""
    schemas_dir = Path(__file__).parent / "validatore_fatture" / "schemas"
    schemas_dir.mkdir(exist_ok=True)

    # URL degli schema XSD ufficiali (versione 1.9)
    # Nota: questi URL potrebbero cambiare, verificare su:
    # https://www.agenziaentrate.gov.it/portale/specifiche-tecniche-versione-1.9
    schemas = {
        "Schema_VFPR12.xsd": "https://www.agenziaentrate.gov.it/portale/documents/20143/2370834/Schema_VFPR12.xsd",
        "Schema_VFSM10.xsd": "https://www.agenziaentrate.gov.it/portale/documents/20143/2370834/Schema_VFSM10.xsd",
        "MessaggiFatturaTypes_v1.0.xsd": "https://www.agenziaentrate.gov.it/portale/documents/20143/2370834/MessaggiFatturaTypes_v1.0.xsd",
    }

    print("Download schema XSD dall'Agenzia delle Entrate...")
    print(f"Directory di destinazione: {schemas_dir}")
    print("-" * 60)

    for filename, url in schemas.items():
        output_path = schemas_dir / filename
        print(f"\nDownload: {filename}")
        print(f"  URL: {url}")

        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()

            output_path.write_bytes(response.content)
            print(f"  ✓ Salvato: {output_path}")
            print(f"  Dimensione: {len(response.content)} bytes")

        except requests.RequestException as e:
            print(f"  ✗ Errore download: {e}")
            continue

    print("\n" + "=" * 60)
    print("Download completato!")
    print("\nNOTA: Se alcuni schema non sono stati scaricati, puoi scaricarli")
    print("manualmente dalla pagina:")
    print("https://www.agenziaentrate.gov.it/portale/specifiche-tecniche-versione-1.9")
    print(f"\ne salvarli nella directory: {schemas_dir}")


if __name__ == "__main__":
    download_schemas()
