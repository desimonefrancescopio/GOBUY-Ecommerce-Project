import mysql.connector

print("!!!ATTENZIONE!!!")
print("PER LA CORRETTA ESECUZIONE DEL SEGUENTE PROGRAMMA BISOGNA AVER INSTALLATO IL PACCHETTO 'mysql-connector-python'")
print()

host=str(input("Inserire localhost: "))
user=str(input("Inserire nome utente: "))
password=str(input("Inserire password: "))
db=str(input("Inserire nome del db: "))

try:
    connessione=mysql.connector.connect(host=host,user=user,password=password,db=db)
    print("Connessione avvenuta con successo \n")
except mysql.connector.Error as e:
    print("Errore durante la connessione con MySQL", e)

cursore=connessione.cursor()


def query_1(materia,stato):
    cursore.execute("SELECT DISTINCT LABORATORIO.Nome "
                    "FROM LABORATORIO "
                    "INNER JOIN SPEDIZIONE "
                    "ON LABORATORIO.IDLaboratorio = SPEDIZIONE.IDLaboratorio "
                    "INNER JOIN MATERIA "
                    "ON SPEDIZIONE.IDSpedizione = MATERIA.IDSpedizione "
                    F"WHERE MATERIA.Nome = '{materia}' "
                    F"AND SPEDIZIONE.Stato = '{stato}';")
    risultati = cursore.fetchall()
    return risultati


def query_2(data_start,data_end,tipo,motivo):
    cursore.execute("SELECT DISTINCT CLIENTE.Nome, CLIENTE.Cognome "
                    "FROM TEXTURE,PRODOTTO,CLIENTE,ORDINE,LINEA_ORDINE "
                    "WHERE TEXTURE.IDProdotto=PRODOTTO.IDProdotto and LINEA_ORDINE.IDOrdine=ordine.IDOrdine "
                    F"AND ordine.IDCliente=CLIENTE.IDCliente and TEXTURE.Motivo='{motivo}' and PRODOTTO.Tipo='{tipo}' " 
                    F"AND ordine.DataOrdine between '{data_start}' and '{data_end}';")
    risultati = cursore.fetchall()
    return risultati

def query_3():
    cursore.execute("SELECT DISTINCT NomeMagazzino "
                    "FROM DISPONIBILITA "
                    "WHERE DISPONIBILITA.IDProdotto = (SELECT IDProdotto FROM MaxID);")

    risultati = cursore.fetchall()
    return risultati


def query_4(n_view):
    if n_view==1:
        cursore.execute("SELECT IDProdotto "
                        "FROM countProdotto "
                        "WHERE massimo = (SELECT MAX(massimo) "
                        "FROM countProdotto);")
    elif n_view==2:
        cursore.execute("SELECT IDProdotto "
                        "FROM countProdottononconsegnato "
                        "WHERE massimo = (SELECT max(massimo) "
                        "FROM countProdottononconsegnato);")

    risultati = cursore.fetchall()
    return risultati

def query_5(sex):
    if sex==1:
        cursore.execute("SELECT DISTINCT LABORATORIO.Nome "
                        "FROM LABORATORIO "
                        "INNER JOIN PRODOTTO "
                        "ON LABORATORIO.IDLaboratorio = PRODOTTO.IDLaboratorio "
                        "WHERE PRODOTTO.IDProdotto LIKE '%0' "
                        "OR PRODOTTO.IDProdotto LIKE '%2' " 
                        "OR PRODOTTO.IDProdotto LIKE '%4' "
                        "OR PRODOTTO.IDProdotto LIKE '%6'"
                        "OR PRODOTTO.IDProdotto LIKE '%8' ;")
    elif sex==2:
        cursore.execute("SELECT DISTINCT LABORATORIO.Nome "
                        "FROM LABORATORIO "
                        "INNER JOIN PRODOTTO "
                        "ON LABORATORIO.IDLaboratorio = PRODOTTO.IDLaboratorio "
                        "WHERE PRODOTTO.IDProdotto LIKE '%1' "
                        "OR PRODOTTO.IDProdotto LIKE '%3' "
                        "OR PRODOTTO.IDProdotto LIKE '%5' "
                        "OR PRODOTTO.IDProdotto LIKE '%7' "
                        "OR PRODOTTO.IDProdotto LIKE '%9' ;")
    risultati = cursore.fetchall()
    return risultati

def query_6(state,corr):
    cursore.execute("SELECT FATTURA.NFattura, CORRIE.Stato, CORRIE.Corriere "
                    "FROM FATTURA, CORRIE "
                    "WHERE FATTURA.IDOrdine=CORRIE.IDOrdine "
                    F"AND CORRIE.Stato = '{state}' "
                    F"AND CORRIE.Corriere='{corr}';")
    risultati = cursore.fetchall()
    return risultati

def query_7(importo,anno):
    cursore.execute("SELECT DISTINCT ORDINE.IDOrdine "
                    "FROM ORDINE "
                    "INNER JOIN FATTURA "
                    "ON ORDINE.IDOrdine = FATTURA.IDOrdine "
                    F"WHERE FATTURA.Importo > {importo} "
                    F"AND YEAR(DataOrdine) = {anno};")
    risultati = cursore.fetchall()
    return risultati

def query_8(bool_val):
    cursore.execute("SELECT DISTINCT ORDINE.NFattura, ORDINE.IDCliente, Cliente.Nome, CLIENTE.Cognome "
                    "FROM ORDINE, FATTURA, CLIENTE "
                    "WHERE ORDINE.NFattura = FATTURA.NFattura "
                    "AND ORDINE.IDCliente = CLIENTE.IDCliente AND "
                    F"FATTURA.Stato = '{bool_val}';")
    risultati = cursore.fetchall()
    return risultati

def query_9(n_order):
    cursore.execute("SELECT Nome, Cognome "
                    "FROM CLIENTE "
                    "INNER JOIN ORDINE "
                    "ON ORDINE.IDCliente = CLIENTE.IDCliente "
                    "GROUP BY CLIENTE.IDCliente "
                    F"HAVING COUNT(ORDINE.IDOrdine) > {n_order};")
    risultati = cursore.fetchall()
    return risultati

def query_10(type):
    cursore.execute("SELECT COUNT(*) AS Quantità, NomFab "
                    "FROM ACD "
                    "GROUP BY NomFab "
                    F"ORDER BY Quantità {type}")
    risultati = cursore.fetchall()
    return risultati

count=0
state=0
while state!=1:
    print("#1  ESTRARRE I NOMI DEI LABORATORI CHE HANNO RICEVUTO UNA SPEDIZIONE DI UNO SPECIFICO PRODOTTO")
    print("#2  ESTRARRE NOME E COGNOME DEI CLIENTI CHE IN UN RANGE DI TEMPO HANNO"
          " ACQUISTATO UN DETERMINATO TIPO DI PRODOTTO CON UN MOTIVO PARTICOLARE ")
    print("#3  ESTRARRE IL NOME DEL MAGAZZINO LA CUI DIFFERENZA TRA COSTO DEL PRODOTTO E PREZZO È MASSIMIZZATA")
    print("#4  ESTRARRE IL PRODOTTO CHE RISULTA ESSERE IL PIÙ O IL MENO CONSEGNATO")
    print("#5  ESTRARRE I NOMI DEI LABORATORI CHE PRODUCONO PRODOTTI MASCHILI O FEMMINILI")
    print("#6  ESTRARRE LE FATTURE RIGUARDANTI GLI ORDINI CONSEGNATI O NON CONSEGNATI DA UN DETERMINATO CORRIERE")
    print("#7  ESTRARRE GLI ID DEGLI ORDINI A CUI CORRISPONDE ALMENO UNA FATTURA CON UN IMPORTO SUPERIORE"
          " A UN TOT EURO NEL 2021 O NEL 2022")
    print("#8  ESTRARRE IL NUMERO DELLE FATTURE E IL CLIENTE IL CUI STATO DELLA FATTURA È \"True\" o \"False\"")
    print("#9  ESTRARRE I CLIENTI CHE HANNO FATTO PIÙ DI TOT ORDINI")
    print("#10 VISUALIZZARE I NOMI DELLE FABBRICHE CHE FORNISCONO MATERIE PRIME IN ORDINE"
          "CRESCENTE O DECRESCENTE")

    print()

    query_n = int(input("DIGITARE IL NUMERO DELLA QUERY CHE SI DESIDERA IMPLEMENTARE:\n"))
    print()
    print()
    print(F"LA QUERY SCELTA È LA NUMERO {query_n}")


    if query_n==1:
        print("#1  ESTRARRE I NOMI DEI LABORATORI CHE HANNO RICEVUTO UNA SPEDIZIONE DI UNO SPECIFICO PRODOTTO")
        print()
        print("SPECIFICARE LA MATERIA:")
        print("#1 bottone")
        print("#2 jeans")
        print("#3 cotone")
        print("#4 cerniera")
        print("#5 seta")
        print("#6 laccio")
        print("#7 fibbia")
        print("#8 elastico")
        print("#9 lana")
        materia_n=int(input())
        materia=["bottone","jeans","cotone","cerniera","seta","laccio","fibbia","elastico","lana"]
        print()
        print(F"DIGITARE \n#1 SE SI VUOLE VISUALIZZARE I LABORATORI CHE HANNO RICEVUTO UNA SPEDIZIONE DI {materia[materia_n-1]} "
              F"\n#2 SE SI VUOLE VISUALIZZARE I LABORATORI IL CUI STATO DELLA SPEDIZIONE DI {materia[materia_n-1]} È 'In consegna'"
              F"\n#3 SE SI VUOLE VISUALIZZARE I LABORATORI IL CUI STATO DELLA SPEDIZIONE DI {materia[materia_n-1]} È 'In Preparazione'")
        stato_n=int(input())
        stato=["Consegnato","In consegna","In Preparazione"]
        print()
        print(F"NOMI DEI LABORATORI IL CUI STATO DELLA SPEDIZIONE DI '{materia[materia_n-1]}' È '{stato[stato_n-1]}':")
        print()
        print()
        count_f=0
        for i in query_1(materia[materia_n-1],stato[stato_n-1]):
            count_f+=1
            print(F"Nome:  {i[0]}")
            print()
        print()
        print(F"LA QUERY HA ESTRATTO '{count_f}' ELEMENTI")
        print("QUERY ESEGUITA CORRETTAMENTE")
        count += 1

    elif query_n==2:
        print("#2  ESTRARRE NOME E COGNOME DEI CLIENTI CHE IN UN RANGE DI TEMPO HANNO"
              " ACQUISTATO UN DETERMINATO TIPO DI PRODOTTO CON UN MOTIVO PARTICOLARE ")
        print()
        print("SPECIFICARE UNA DATA DI INIZIO E FINE RANGE CONSIDERANDO CHE GLI ORDINI VANNO "
              "DAL '2021-04-12' AL '2022-02-16'")
        print("IL FORMATO DELLA DATA DEVE ESSERE IL SEGUENTE 'AAAA-MM-GG'!!!")
        print("Inserire data di inizio range:")
        data_start = str(input())
        print("Inserire data di fine range:")
        data_end = str(input())
        print()
        print("SPECIFICARE IL TIPO DI PRODOTTO:")
        print("#1 Tuta")
        print("#2 Jeans")
        print("#3 T-Shirt")
        print("#4 Camicia")
        print("#5 Felpa")
        tipo_n=int(input())
        tipo=["Tuta","Jeans","T-Shirt","Camicia","Felpa"]
        print()
        print("SPECIFICARE IL MOTIVO DEL PRODOTTO:")
        print("#1 01")
        print("#2 02")
        print("#3 03")
        motivo_n=int(input())
        motivo=["01","02","03"]
        print()
        print()
        print(F"NOME E COGNOME DEI CLIENTI CHE DAL '{data_start}' AL '{data_end}' HANNO ACQUISTATO '{tipo[tipo_n-1]}' "
              F"CON MOTIVO '{motivo[motivo_n-1]}'")
        print()
        count_f=0
        for i in query_2(data_start,data_end,tipo[tipo_n-1],motivo[motivo_n-1]):
            count_f+=1
            print(F"Nome:     {i[0]}")
            print(F"Cognome:  {i[1]}")
            print()
        print()
        print(F"LA QUERY HA ESTRATTO '{count_f}' ELEMENTI")
        print("QUERY ESEGUITA CORRETTAMENTE")
        count += 1

    elif query_n==3:
        print("#3  ESTRARRE IL NOME DEL MAGAZZINO LA CUI DIFFERENZA TRA COSTO DEL PRODOTTO E PREZZO È MASSIMIZZATA")
        print()
        print()
        print("NOMI DEI MAGAZZINI LA CUI DIFFERENZA TRA COSTO DEL PRODOTTO E PREZZO È MASSIMIZZATA:")
        print()
        count_f=0
        for i in query_3():
            count_f+=1
            print(F"NOME MAGAZZINO:  {i[0]}")
            print()
        print()
        print(F"LA QUERY HA ESTRATTO '{count_f}' ELEMENTI")
        print("QUERY ESEGUITA CORRETTAMENTE")
        count += 1

    elif query_n==4:
        print("#4  ESTRARRE IL PRODOTTO CHE RISULTA ESSERE IL PIÙ O IL MENO CONSEGNATO")
        print()
        print("DIGITARE:")
        print("#1  PER VISUALIZZARE IL PRODOTTO PIÙ CONSEGNATO")
        print("#2  PER VISUALIZZARE IL PRODOTTO MENO CONSEGNATO")
        n_view = int(input())
        print()
        print()
        if n_view==1:
            print("ID DEL PRODOTTO PIÙ CONSEGNATO:")
        elif n_view==2:
            print("ID DEL PRODOTTO MENO CONSEGNATO:")
        print()
        count_f=0
        for i in query_4(n_view):
            count_f+=1
            print(F"ID:  {i[0]}")
            print()
        print()
        print(F"LA QUERY HA ESTRATTO '{count_f}' ELEMENTI")
        print("QUERY ESEGUITA CORRETTAMENTE")
        count += 1

    elif query_n==5:
        print("#5  ESTRARRE I NOMI DEI LABORATORI CHE PRODUCONO PRODOTTI MASCHILI O FEMMINILI")
        print()
        print("DIGITARE:")
        print("#1  SE SI VOGLIONO ESTRARRE I NOMI DEI LABORATRI CHE PRODUCONO PRODOTTI MASCHILI")
        print("#2  SE SI VOGLIONO ESTRARRE I NOMI DEI LABORATRI CHE PRODUCONO PRODOTTI FEMMINILI")
        sex=int(input())
        print()
        print()
        if sex==1:
            print("NOMI DEI LABORATORI CHE PRODUCONO PRODOTTI MASCHILI:")
        elif sex==2:
            print("NOMI DEI LABORATORI CHE PRODUCONO PRODOTTI FEMMINILI:")
        print()
        count_f=0
        for i in query_5(sex):
            count_f+=1
            print(F"NOME:  {i[0]}")
        print()
        print(F"LA QUERY HA ESTRATTO '{count_f}' ELEMENTI")
        print("QUERY ESEGUITA CORRETTAMENTE")
        count += 1

    elif query_n==6:
        print("#6  ESTRARRE LE FATTURE RIGUARDANTI GLI ORDINI CONSEGNATI O NON CONSEGNATI DA UN DETERMINATO CORRIERE")
        print()
        print("DIGITARE:")
        print("#1  PER LO STATO DEGLI ORDINI 'Consegnato'")
        print("#2  PER LO STATO DEGLI ORDINI 'In Consegna'")
        print("#3  PER LO STATO DEGLI ORDINI 'In Preparazione'")
        state_n=int(input())
        state=["Consegnato","In Consegna","In Preparazione"]
        print()
        print("DIGITARE IL NUMERO DEL CORRIERE:")
        print("#1  'SDA'")
        print("#2  'DHL'")
        print("#3  'GLS'")
        print("#4  'TNT'")
        print("#5  'UPS'")
        print("#6  'NEXIVE'")
        print("#7  'BRT'")
        corr_n=int(input())
        corr=["SDA","DHL","GLS","TNT","UPS","NEXIVE","BRT"]
        print()
        print()
        print(F"FATTURE RIGUARDANTI GLI ORDINI IL CUI STATO È '{state[state_n-1]}' GESTITE DA '{corr[corr_n-1]}':")
        print()
        count_f=0
        for i in query_6(state[state_n-1],corr[corr_n-1]):
            count_f+=1
            print(F"NUMERO FATTURA:  {i[0]}")
            print(F"STATO:           {i[1]}")
            print(F"CORRIERE:        {i[2]}")
            print()
        print()
        print(F"LA QUERY HA ESTRATTO '{count_f}' ELEMENTI")
        print("QUERY ESEGUITA CORRETTAMENTE")
        count += 1

    elif query_n==7:
        print("#7  ESTRARRE GLI ID DEGLI ORDINI A CUI CORRISPONDE ALMENO UNA FATTURA CON UN IMPORTO SUPERIORE"
              " A UN TOT EURO NEL 2021 O NEL 2022")
        print()
        print("DIGITARE L'IMPORTO CONSIDERANDO CHE LA FATTURA PIÙ BASSA È DI €11.50, LA MEDIA È DI €5044.08 E LA "
              "PIÙ ALTA È DI €9991.41")
        importo=float(input())
        print()
        print("DIGITARE:")
        print("#1  PER L'ANNO 2021")
        print("#2  PER L'ANNO 2022")
        anno_n=int(input())
        anno=["2021","2022"]
        print()
        print()
        print("ID DEGLI ORDINI A CUI CORRISPONDE ALMENO UNA FATTURA CON UN IMPORTO SUPERIORE"
              F" A '€{importo}' NEL '{anno[anno_n-1]}':")
        print()
        count_f=0
        for i in query_7(importo,anno[anno_n-1]):
            count_f+=1
            print(F"ID: {i[0]}")
            print()
        print()
        print(F"LA QUERY HA ESTRATTO '{count_f}' ELEMENTI")
        print("QUERY ESEGUITA CORRETTAMENTE")
        count += 1

    elif query_n==8:
        print("#8  ESTRARRE IL NUMERO DELLE FATTURE E IL CLIENTE IL CUI STATO DELLA FATTURA È \"True\" o \"False\"")
        print()
        print("DIGITARE:")
        print("#1  Per 'True'")
        print("#2  Per 'False'")
        bool_n=int(input())
        bool_val=["true","false"]
        print()
        print()
        print(F"NUMERO DELLE FATTURE E IL CLIENTE IL CUI STATO DELLA FATTURA È '{bool_val[bool_n-1]}':")
        print()
        count_f=0
        for i in query_8(bool_val[bool_n-1]):
            count_f+=1
            print(F"NUMERO FATTURA:  {i[0]}")
            print(F"ID CLIENTE:      {i[1]}")
            print(F"NOME CLIENTE:    {i[2]}")
            print(F"COGNOME CLIENTE: {i[3]}")
            print()
        print()
        print(F"LA QUERY HA ESTRATTO '{count_f}' ELEMENTI")
        print("QUERY ESEGUITA CORRETTAMENTE")
        count += 1

    elif query_n==9:
        print("#9  ESTRARRE I CLIENTI CHE HANNO FATTO PIÙ DI TOT ORDINI")
        print()
        print("SPECIFICARE IL NUMERO DI ORDINI:")
        n_order=int(input())
        print()
        print()
        print(F"NOME E COGNOME DEI CLIENTI CHE HANNO FATTO PIÙ DI {n_order} ORDINI")
        print()
        count_f=0
        for i in query_9(n_order):
            count_f+=1
            print(F"NOME:     {i[0]}")
            print(F"COGNOME:  {i[1]}")
            print()
        print()
        print(F"LA QUERY HA ESTRATTO '{count_f}' ELEMENTI")
        print("QUERY ESEGUITA CORRETTAMENTE")
        count += 1

    elif query_n==10:
        print("#10 VISUALIZZARE I NOMI DELLE FABBRICHE CHE FORNISCONO MATERIE PRIME IN ORDINE"
              "CRESCENTE O DECRESCENTE")
        print()
        print("DIGITARE:")
        print("#1  CRESCENTE")
        print("#2  DECRESCENTE")
        type_n=int(input())
        type=["ASC","DESC"]
        print()
        print()
        if type_n==1:
            print("NOMI DELLE FABBRICHE CHE FORNISCONO MATERIE PRIME IN ORDINE CRESCENTE:")
        elif type_n==2:
            print("NOMI DELLE FABBRICHE CHE FORNISCONO MATERIE PRIME IN ORDINE DECRESCENTE:")
        print()
        count_f=0
        for i in query_10(type[type_n-1]):
            count_f+=1
            print(F"ID MATERIA:    {i[0]}")
            print(F"NOME FABBRICA: {i[1]}")
            print()
        print()
        print(F"LA QUERY HA ESTRATTO '{count_f}' ELEMENTI")
        print("QUERY ESEGUITA CORRETTAMENTE")
        count+=1
    else:
        print("ERRORE!!! LE QUERY SONO DA 1 A 10")
    print()
    print()
    print("DIGITARE:")
    print("#0 SE VUOI SVOLGERE ALTRE QUERY")
    print("#1 SE NON VUOI SVOLGERE ALTRE QUERY")
    state=int(input())
    print()
    print()
    if state==1:
        cursore.close()
        connessione.close()
        print(F"CONTEGGIO QUERY SVOLTE: {count}")
        print("Connessione MySQL chiusa")

