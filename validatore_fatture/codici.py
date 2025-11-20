"""Dizionari per la decodifica dei codici delle fatture elettroniche."""

# Tipi di documento
TIPI_DOCUMENTO = {
    "TD01": "Fattura",
    "TD02": "Acconto/Anticipo su fattura",
    "TD03": "Acconto/Anticipo su parcella",
    "TD04": "Nota di credito",
    "TD05": "Nota di debito",
    "TD06": "Parcella",
    "TD16": "Integrazione fattura reverse charge interno",
    "TD17": "Integrazione/autofattura per acquisto servizi dall'estero",
    "TD18": "Integrazione per acquisto di beni intracomunitari",
    "TD19": "Integrazione/autofattura per acquisto di beni ex art.17 c.2 DPR 633/72",
    "TD20": "Autofattura per regolarizzazione e integrazione delle fatture (ex art.6 c.8 d.lgs. 471/97 o art.46 c.5 D.L. 331/93)",
    "TD21": "Autofattura per splafonamento",
    "TD22": "Estrazione beni da Deposito IVA",
    "TD23": "Estrazione beni da Deposito IVA con versamento dell'IVA",
    "TD24": "Fattura differita di cui all'art.21, comma 4, lett. a)",
    "TD25": "Fattura differita di cui all'art.21, comma 4, terzo periodo lett. b)",
    "TD26": "Cessione di beni ammortizzabili e per passaggi interni (ex art.36 DPR 633/72)",
    "TD27": "Fattura per autoconsumo o per cessioni gratuite senza rivalsa",
    "TD28": "Acquisti da San Marino con IVA (fattura cartacea)",
    "TD29": "Comunicazione di omessa/irregolare fatturazione",
}

# Regimi fiscali
REGIMI_FISCALI = {
    "RF01": "Regime ordinario",
    "RF02": "Regime dei contribuenti minimi (art.1, c.96-117, L. 244/2007)",
    "RF04": "Agricoltura e attività connesse e pesca (artt.34 e 34-bis, DPR 633/1972)",
    "RF05": "Vendita sali e tabacchi (art.74, c.1, DPR 633/1972)",
    "RF06": "Commercio dei fiammiferi (art.74, c.1, DPR 633/1972)",
    "RF07": "Editoria (art.74, c.1, DPR 633/1972)",
    "RF08": "Gestione di servizi di telefonia pubblica (art.74, c.1, DPR 633/1972)",
    "RF09": "Rivendita di documenti di trasporto pubblico e di sosta (art.74, c.1, DPR 633/1972)",
    "RF10": "Intrattenimenti, giochi e altre attività di cui alla tariffa allegata al DPR 640/72 (art.74, c.6, DPR 633/1972)",
    "RF11": "Agenzie di viaggio e turismo (art.74-ter, DPR 633/1972)",
    "RF12": "Agriturismo (art.5, c.2, L. 413/1991)",
    "RF13": "Vendite a domicilio (art.25-bis, c.6, DPR 600/1973)",
    "RF14": "Rivendita di beni usati, di oggetti d'arte, d'antiquariato o da collezione (art.36, DL 41/1995)",
    "RF15": "Agenzie di vendite all'asta di oggetti d'arte, antiquariato o da collezione (art.40-bis, DL 41/1995)",
    "RF16": "IVA per cassa P.A. (art.6, c.5, DPR 633/1972)",
    "RF17": "IVA per cassa (art.32-bis, DL 83/2012)",
    "RF18": "Altro",
    "RF19": "Regime forfettario (art.1, c.54-89, L. 190/2014)",
    "RF20": "Regime forfettario transfrontaliero",
}

# Natura IVA (per operazioni non imponibili, esenti, ecc.)
NATURA_IVA = {
    "N1": "Escluse ex art.15",
    "N2.1": "Non soggette ad IVA ai sensi degli artt. da 7 a 7-septies del DPR 633/72",
    "N2.2": "Non soggette - altri casi",
    "N3.1": "Non imponibili - esportazioni",
    "N3.2": "Non imponibili - cessioni intracomunitarie",
    "N3.3": "Non imponibili - cessioni verso San Marino",
    "N3.4": "Non imponibili - operazioni assimilate alle cessioni all'esportazione",
    "N3.5": "Non imponibili - a seguito di dichiarazioni d'intento",
    "N3.6": "Non imponibili - altre operazioni che non concorrono alla formazione del plafond",
    "N4": "Esenti",
    "N5": "Regime del margine / IVA non esposta in fattura",
    "N6.1": "Inversione contabile - cessione di rottami e altri materiali di recupero",
    "N6.2": "Inversione contabile - cessione di oro e argento puro",
    "N6.3": "Inversione contabile - subappalto nel settore edile",
    "N6.4": "Inversione contabile - cessione di fabbricati",
    "N6.5": "Inversione contabile - cessione di telefoni cellulari",
    "N6.6": "Inversione contabile - cessione di prodotti elettronici",
    "N6.7": "Inversione contabile - prestazioni comparto edile e settori connessi",
    "N6.8": "Inversione contabile - operazioni settore energetico",
    "N6.9": "Inversione contabile - altri casi",
    "N7": "IVA assolta in altro stato UE (vendite a distanza ex art.40 c.3 e 4 e art.41 c.1 lett. b, DL 331/93; prestazione di servizi di telecomunicazioni, tele-radiodiffusione ed elettronici ex art.7-sexies lett. f, g, art.74-sexies DPR 633/72)",
}

# Condizioni di pagamento
CONDIZIONI_PAGAMENTO = {
    "TP01": "Pagamento a rate",
    "TP02": "Pagamento completo",
    "TP03": "Anticipo",
}

# Modalità di pagamento
MODALITA_PAGAMENTO = {
    "MP01": "Contanti",
    "MP02": "Assegno",
    "MP03": "Assegno circolare",
    "MP04": "Contanti presso Tesoreria",
    "MP05": "Bonifico",
    "MP06": "Vaglia cambiario",
    "MP07": "Bollettino bancario",
    "MP08": "Carta di pagamento",
    "MP09": "RID",
    "MP10": "RID utenze",
    "MP11": "RID veloce",
    "MP12": "Riba",
    "MP13": "MAV",
    "MP14": "Quietanza erario",
    "MP15": "Giroconto su conti di contabilità speciale",
    "MP16": "Domiciliazione bancaria",
    "MP17": "Domiciliazione postale",
    "MP18": "Bollettino di c/c postale",
    "MP19": "SEPA Direct Debit",
    "MP20": "SEPA Direct Debit CORE",
    "MP21": "SEPA Direct Debit B2B",
    "MP22": "Trattenuta su somme già riscosse",
    "MP23": "PagoPA",
}

# Formato trasmissione
FORMATO_TRASMISSIONE = {
    "FPA12": "Fattura verso PA (versione 1.2)",
    "FPR12": "Fattura verso privati (versione 1.2)",
    "FSM10": "Fattura semplificata (versione 1.0)",
}

# Tipo cassa previdenziale
TIPO_CASSA = {
    "TC01": "Cassa nazionale previdenza e assistenza avvocati e procuratori legali",
    "TC02": "Cassa previdenza dottori commercialisti",
    "TC03": "Cassa previdenza e assistenza geometri",
    "TC04": "Cassa nazionale previdenza e assistenza ingegneri e architetti liberi professionisti",
    "TC05": "Cassa nazionale del notariato",
    "TC06": "Cassa nazionale previdenza e assistenza ragionieri e periti commerciali",
    "TC07": "Ente nazionale assistenza agenti e rappresentanti di commercio (ENASARCO)",
    "TC08": "Ente nazionale previdenza e assistenza consulenti del lavoro (ENPACL)",
    "TC09": "Ente nazionale previdenza e assistenza medici (ENPAM)",
    "TC10": "Ente nazionale previdenza e assistenza farmacisti (ENPAF)",
    "TC11": "Ente nazionale previdenza e assistenza veterinari (ENPAV)",
    "TC12": "Ente nazionale previdenza e assistenza impiegati dell'agricoltura (ENPAIA)",
    "TC13": "Fondo previdenza impiegati imprese di spedizione e agenzie marittime",
    "TC14": "Istituto nazionale previdenza giornalisti italiani (INPGI)",
    "TC15": "Opera nazionale assistenza orfani sanitari italiani (ONAOSI)",
    "TC16": "Cassa autonoma assistenza integrativa giornalisti italiani (CASAGIT)",
    "TC17": "Ente previdenza periti industriali e periti industriali laureati (EPPI)",
    "TC18": "Ente previdenza e assistenza pluricategoriale (EPAP)",
    "TC19": "Ente nazionale previdenza e assistenza biologi (ENPAB)",
    "TC20": "Ente nazionale previdenza e assistenza professione infermieristica (ENPAPI)",
    "TC21": "Ente nazionale previdenza e assistenza psicologi (ENPAP)",
    "TC22": "INPS",
}

# Tipo ritenuta
TIPO_RITENUTA = {
    "RT01": "Ritenuta persone fisiche",
    "RT02": "Ritenuta persone giuridiche",
    "RT03": "Contributo INPS",
    "RT04": "Contributo ENASARCO",
    "RT05": "Contributo ENPAM",
    "RT06": "Altro contributo previdenziale",
}

# Esigibilità IVA
ESIGIBILITA_IVA = {
    "I": "IVA ad esigibilità immediata",
    "D": "IVA ad esigibilità differita",
    "S": "Scissione dei pagamenti",
}


def decodifica_codice(tipo: str, codice: str) -> str:
    """
    Decodifica un codice in base al tipo.

    Args:
        tipo: Tipo di codice (es. 'TipoDocumento', 'RegimeFiscale', ecc.)
        codice: Codice da decodificare

    Returns:
        Descrizione del codice o il codice stesso se non trovato
    """
    dizionari = {
        "TipoDocumento": TIPI_DOCUMENTO,
        "RegimeFiscale": REGIMI_FISCALI,
        "Natura": NATURA_IVA,
        "CondizioniPagamento": CONDIZIONI_PAGAMENTO,
        "ModalitaPagamento": MODALITA_PAGAMENTO,
        "FormatoTrasmissione": FORMATO_TRASMISSIONE,
        "TipoCassa": TIPO_CASSA,
        "TipoRitenuta": TIPO_RITENUTA,
        "EsigibilitaIVA": ESIGIBILITA_IVA,
    }

    dizionario = dizionari.get(tipo, {})
    return dizionario.get(codice, codice)


def formatta_con_descrizione(codice: str, descrizione: str) -> str:
    """
    Formatta un codice con la sua descrizione.

    Args:
        codice: Il codice
        descrizione: La descrizione

    Returns:
        Stringa formattata
    """
    if codice == descrizione:
        return codice
    return f"{codice} - {descrizione}"
