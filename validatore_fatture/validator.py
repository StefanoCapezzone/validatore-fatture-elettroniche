"""Modulo per la validazione delle fatture elettroniche XML."""

from pathlib import Path
from typing import Optional, Tuple
from lxml import etree


class FatturaValidator:
    """Validatore per fatture elettroniche italiane."""

    def __init__(self, schema_dir: Optional[Path] = None):
        """
        Inizializza il validatore.

        Args:
            schema_dir: Directory contenente gli schema XSD.
                       Se None, usa la directory schemas del package.
        """
        if schema_dir is None:
            schema_dir = Path(__file__).parent / "schemas"

        self.schema_dir = Path(schema_dir)
        self.schemas = {}
        self._load_schemas()

    def _load_schemas(self) -> None:
        """Carica gli schema XSD dalla directory."""
        # Crea un resolver personalizzato per gestire le dipendenze degli schema
        class LocalResolver(etree.Resolver):
            def __init__(self, schema_dir):
                self.schema_dir = schema_dir

            def resolve(self, url, id, context):
                # Se l'URL contiene xmldsig, cerca lo schema locale
                if "xmldsig" in url or "www.w3.org/2000/09/xmldsig" in url:
                    local_path = self.schema_dir / "xmldsig-core-schema.xsd"
                    if local_path.exists():
                        return self.resolve_filename(str(local_path), context)
                return None

        parser = etree.XMLParser()
        parser.resolvers.add(LocalResolver(self.schema_dir))

        xsd_files = {
            "VFSM10": "Schema_VFSM10.xsd",
            "VFPR12": "Schema_VFPR12.xsd",
            "MessaggiFattura": "MessaggiFatturaTypes_v1.0.xsd",
        }

        for name, filename in xsd_files.items():
            schema_path = self.schema_dir / filename
            if schema_path.exists():
                try:
                    schema_doc = etree.parse(str(schema_path), parser)
                    self.schemas[name] = etree.XMLSchema(schema_doc)
                except Exception as e:
                    print(f"Errore caricamento schema {name}: {e}")

    def validate_file(self, xml_path: Path) -> Tuple[bool, str]:
        """
        Valida un file XML di fattura elettronica.

        Args:
            xml_path: Percorso del file XML da validare.

        Returns:
            Tupla (is_valid, message) dove:
            - is_valid: True se il file è valido, False altrimenti
            - message: Messaggio descrittivo del risultato
        """
        if not xml_path.exists():
            return False, f"File non trovato: {xml_path}"

        try:
            # Parsa il file XML
            xml_doc = etree.parse(str(xml_path))
            root = xml_doc.getroot()

            # Determina quale schema usare basandosi sul namespace o tipo documento
            schema_name = self._detect_schema(root)

            if schema_name not in self.schemas:
                return False, f"Schema XSD non disponibile: {schema_name}"

            schema = self.schemas[schema_name]

            # Valida contro lo schema
            if schema.validate(xml_doc):
                return True, "Fattura valida secondo lo schema XSD"
            else:
                # Raccoglie gli errori di validazione
                errors = []
                for error in schema.error_log:
                    errors.append(f"Riga {error.line}: {error.message}")

                error_msg = "Errori di validazione:\n" + "\n".join(errors)
                return False, error_msg

        except etree.XMLSyntaxError as e:
            return False, f"Errore sintassi XML: {e}"
        except Exception as e:
            return False, f"Errore durante la validazione: {e}"

    def _detect_schema(self, root: etree._Element) -> str:
        """
        Determina quale schema XSD usare basandosi sul documento XML.

        Args:
            root: Elemento root del documento XML.

        Returns:
            Nome dello schema da utilizzare.
        """
        # Controlla il namespace
        namespace = root.nsname if hasattr(root, 'nsname') else None
        tag_name = etree.QName(root).localname if root.tag else ""

        # Logica per determinare lo schema:
        # - FatturaElettronica* -> VFPR12 (fatture ordinarie)
        # - FatturaElettronicaSemplificata -> VFSM10 (fatture semplificate)
        # - Altri tipi -> MessaggiFattura

        if "FatturaElettronicaSemplificata" in tag_name:
            return "VFSM10"
        elif "FatturaElettronica" in tag_name:
            return "VFPR12"
        else:
            # Default a fattura ordinaria
            return "VFPR12"

    def get_invoice_info(self, xml_path: Path) -> dict:
        """
        Estrae informazioni dettagliate dalla fattura XML con decodifica dei codici.

        Args:
            xml_path: Percorso del file XML.

        Returns:
            Dizionario con informazioni sulla fattura.
        """
        if not xml_path.exists():
            return {"error": "File non trovato"}

        try:
            from validatore_fatture.codici import decodifica_codice, formatta_con_descrizione

            tree = etree.parse(str(xml_path))
            root = tree.getroot()

            # NOTA: Molti file XML di fatture non usano correttamente i namespace
            # quindi cerchiamo gli elementi senza prefisso namespace
            info = {}

            # === DATI TRASMISSIONE ===
            id_paese = root.find(".//DatiTrasmissione/IdTrasmittente/IdPaese")
            if id_paese is not None:
                info["trasmittente_paese"] = id_paese.text

            id_codice = root.find(".//DatiTrasmissione/IdTrasmittente/IdCodice")
            if id_codice is not None:
                info["trasmittente_codice"] = id_codice.text

            prog_invio = root.find(".//DatiTrasmissione/ProgressivoInvio")
            if prog_invio is not None:
                info["progressivo_invio"] = prog_invio.text

            formato_elem = root.find(".//DatiTrasmissione/FormatoTrasmissione")
            if formato_elem is not None:
                codice = formato_elem.text
                info["formato_trasmissione"] = formatta_con_descrizione(
                    codice, decodifica_codice("FormatoTrasmissione", codice)
                )

            cod_dest = root.find(".//DatiTrasmissione/CodiceDestinatario")
            if cod_dest is not None:
                info["codice_destinatario"] = cod_dest.text

            pec_dest = root.find(".//DatiTrasmissione/PECDestinatario")
            if pec_dest is not None:
                info["pec_destinatario"] = pec_dest.text

            # === CEDENTE/PRESTATORE ===
            cedente_piva_paese = root.find(".//CedentePrestatore/DatiAnagrafici/IdFiscaleIVA/IdPaese")
            if cedente_piva_paese is not None:
                info["cedente_piva_paese"] = cedente_piva_paese.text

            cedente_piva = root.find(".//CedentePrestatore/DatiAnagrafici/IdFiscaleIVA/IdCodice")
            if cedente_piva is not None:
                info["cedente_piva"] = cedente_piva.text

            cedente_cf = root.find(".//CedentePrestatore/DatiAnagrafici/CodiceFiscale")
            if cedente_cf is not None:
                info["cedente_codice_fiscale"] = cedente_cf.text

            cedente_denom = root.find(".//CedentePrestatore//Denominazione")
            if cedente_denom is not None:
                info["cedente_denominazione"] = cedente_denom.text

            cedente_nome = root.find(".//CedentePrestatore//Nome")
            if cedente_nome is not None:
                info["cedente_nome"] = cedente_nome.text

            cedente_cognome = root.find(".//CedentePrestatore//Cognome")
            if cedente_cognome is not None:
                info["cedente_cognome"] = cedente_cognome.text

            regime_elem = root.find(".//CedentePrestatore/DatiAnagrafici/RegimeFiscale")
            if regime_elem is not None:
                codice = regime_elem.text
                info["regime_fiscale"] = formatta_con_descrizione(
                    codice, decodifica_codice("RegimeFiscale", codice)
                )

            # Sede cedente
            cedente_indirizzo = root.find(".//CedentePrestatore/Sede/Indirizzo")
            if cedente_indirizzo is not None:
                info["cedente_indirizzo"] = cedente_indirizzo.text

            cedente_cap = root.find(".//CedentePrestatore/Sede/CAP")
            if cedente_cap is not None:
                info["cedente_cap"] = cedente_cap.text

            cedente_comune = root.find(".//CedentePrestatore/Sede/Comune")
            if cedente_comune is not None:
                info["cedente_comune"] = cedente_comune.text

            cedente_prov = root.find(".//CedentePrestatore/Sede/Provincia")
            if cedente_prov is not None:
                info["cedente_provincia"] = cedente_prov.text

            cedente_nazione = root.find(".//CedentePrestatore/Sede/Nazione")
            if cedente_nazione is not None:
                info["cedente_nazione"] = cedente_nazione.text

            # === CESSIONARIO/COMMITTENTE ===
            cess_piva_paese = root.find(".//CessionarioCommittente/DatiAnagrafici/IdFiscaleIVA/IdPaese")
            if cess_piva_paese is not None:
                info["cessionario_piva_paese"] = cess_piva_paese.text

            cessionario_piva = root.find(".//CessionarioCommittente/DatiAnagrafici/IdFiscaleIVA/IdCodice")
            if cessionario_piva is not None:
                info["cessionario_piva"] = cessionario_piva.text

            cess_cf = root.find(".//CessionarioCommittente/DatiAnagrafici/CodiceFiscale")
            if cess_cf is not None:
                info["cessionario_codice_fiscale"] = cess_cf.text

            cessionario_denom = root.find(".//CessionarioCommittente//Denominazione")
            if cessionario_denom is not None:
                info["cessionario_denominazione"] = cessionario_denom.text

            cess_nome = root.find(".//CessionarioCommittente//Nome")
            if cess_nome is not None:
                info["cessionario_nome"] = cess_nome.text

            cess_cognome = root.find(".//CessionarioCommittente//Cognome")
            if cess_cognome is not None:
                info["cessionario_cognome"] = cess_cognome.text

            # Sede cessionario
            cess_indirizzo = root.find(".//CessionarioCommittente/Sede/Indirizzo")
            if cess_indirizzo is not None:
                info["cessionario_indirizzo"] = cess_indirizzo.text

            cess_cap = root.find(".//CessionarioCommittente/Sede/CAP")
            if cess_cap is not None:
                info["cessionario_cap"] = cess_cap.text

            cess_comune = root.find(".//CessionarioCommittente/Sede/Comune")
            if cess_comune is not None:
                info["cessionario_comune"] = cess_comune.text

            cess_prov = root.find(".//CessionarioCommittente/Sede/Provincia")
            if cess_prov is not None:
                info["cessionario_provincia"] = cess_prov.text

            cess_nazione = root.find(".//CessionarioCommittente/Sede/Nazione")
            if cess_nazione is not None:
                info["cessionario_nazione"] = cess_nazione.text

            # === DATI GENERALI DOCUMENTO ===
            tipo_doc_elem = root.find(".//DatiGeneraliDocumento/TipoDocumento")
            if tipo_doc_elem is not None:
                codice = tipo_doc_elem.text
                info["tipo_documento"] = formatta_con_descrizione(
                    codice, decodifica_codice("TipoDocumento", codice)
                )

            divisa_elem = root.find(".//DatiGeneraliDocumento/Divisa")
            if divisa_elem is not None:
                info["divisa"] = divisa_elem.text

            data_elem = root.find(".//DatiGeneraliDocumento/Data")
            if data_elem is not None:
                info["data"] = data_elem.text

            numero_elem = root.find(".//DatiGeneraliDocumento/Numero")
            if numero_elem is not None:
                info["numero"] = numero_elem.text

            importo_elem = root.find(".//DatiGeneraliDocumento/ImportoTotaleDocumento")
            if importo_elem is not None:
                info["importo_totale"] = f"{importo_elem.text} {info.get('divisa', 'EUR')}"

            # === DATI BENI/SERVIZI ===
            # Conta le linee
            linee = root.findall(".//DettaglioLinee")
            if linee:
                info["numero_righe"] = str(len(linee))

            # Riepiloghi IVA
            riepiloghi = root.findall(".//DatiRiepilogo")
            if riepiloghi:
                iva_info = []
                for riepilogo in riepiloghi:
                    aliquota = riepilogo.find("AliquotaIVA")
                    imponibile = riepilogo.find("ImponibileImporto")
                    imposta = riepilogo.find("Imposta")
                    natura = riepilogo.find("Natura")

                    if aliquota is not None and imponibile is not None:
                        riga = f"{aliquota.text}%: Imponibile {imponibile.text}"
                        if imposta is not None:
                            riga += f", Imposta {imposta.text}"
                        if natura is not None:
                            desc = decodifica_codice("Natura", natura.text)
                            riga += f" ({desc})"
                        iva_info.append(riga)

                if iva_info:
                    info["riepilogo_iva"] = " | ".join(iva_info)

            # === DATI PAGAMENTO ===
            condizioni_elem = root.find(".//DatiPagamento/CondizioniPagamento")
            if condizioni_elem is not None:
                codice = condizioni_elem.text
                info["condizioni_pagamento"] = formatta_con_descrizione(
                    codice, decodifica_codice("CondizioniPagamento", codice)
                )

            modalita_elem = root.find(".//DatiPagamento/DettaglioPagamento/ModalitaPagamento")
            if modalita_elem is not None:
                codice = modalita_elem.text
                info["modalita_pagamento"] = formatta_con_descrizione(
                    codice, decodifica_codice("ModalitaPagamento", codice)
                )

            importo_pag_elem = root.find(".//DatiPagamento/DettaglioPagamento/ImportoPagamento")
            if importo_pag_elem is not None:
                info["importo_pagamento"] = f"{importo_pag_elem.text} {info.get('divisa', 'EUR')}"

            scadenza_elem = root.find(".//DatiPagamento/DettaglioPagamento/DataScadenzaPagamento")
            if scadenza_elem is not None:
                info["scadenza_pagamento"] = scadenza_elem.text

            return info

        except Exception as e:
            return {"error": str(e)}
