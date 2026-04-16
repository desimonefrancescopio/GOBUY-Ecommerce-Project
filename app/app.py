from flask import Flask, render_template, request, redirect
import sqlite3
import mysql.connector

host= "127.0.0.1"
user="root"
password="TUA_PASSWORD"
dab="Ecommerce"
connessione=mysql.connector.connect(host=host,user=user,password=password,db=dab)
cursore=connessione.cursor()

app=Flask(__name__)




@app.route('/')
def index():
    connection = sqlite3.connect("database.db")
    connection.row_factory = sqlite3.Row
    posts=connection.execute("SELECT * FROM posts").fetchall()
    connection.close()
    return render_template("index.html", posts=posts)

@app.route("/Info")
def Info():
    connection = sqlite3.connect("database.db")
    connection.row_factory = sqlite3.Row
    posts = connection.execute("SELECT * FROM posts").fetchall()
    connection.close()
    return render_template("Info.html", posts=posts)


@app.route("/Schemi")
def Ecommerce():
     return render_template("Schemi.html")

@app.route("/Query")
def Query():
    return render_template("Query.html", cursore=cursore)


@app.route("/Query/1")
def Query1():
    connection = sqlite3.connect("materie.db")
    connection.row_factory = sqlite3.Row
    materie = connection.execute("SELECT * FROM materie").fetchall()
    connection.close()
    connection = sqlite3.connect("stati.db")
    connection.row_factory = sqlite3.Row
    stati = connection.execute("SELECT * FROM stati").fetchall()
    connection.close()
    return render_template("Query_1.html", materie=materie, stati=stati)

#<int:idm>/<int:ids>
@app.route("/soluzione/1", methods=("POST","POST"))
def Query_1():
    idm=request.form["idm"]
    ids=request.form["ids"]
    connection = sqlite3.connect("materie.db")
    connection.row_factory = sqlite3.Row
    materia = connection.execute("SELECT materia FROM materie WHERE id=?", (idm,)).fetchall()
    connection.close()
    connection = sqlite3.connect("stati.db")
    connection.row_factory = sqlite3.Row
    stato = connection.execute("SELECT stato FROM stati WHERE id=?", (ids,)).fetchall()
    connection.close()
    cursore.execute("SELECT DISTINCT LABORATORIO.Nome "
                    "FROM LABORATORIO "
                    "INNER JOIN SPEDIZIONE "
                    "ON LABORATORIO.IDLaboratorio = SPEDIZIONE.IDLaboratorio "
                    "INNER JOIN MATERIA "
                    "ON SPEDIZIONE.IDSpedizione = MATERIA.IDSpedizione "
                    F"WHERE MATERIA.Nome = '{materia[0][0]}' "
                    F"AND SPEDIZIONE.Stato = '{stato[0][0]}';")
    risultati = cursore.fetchall()
    lunghezza=len(risultati)+1
    connection.close()
    return render_template("Soluzione.html",lunghezza=lunghezza, materia=materia[0][0], stato=stato[0][0],risultati=risultati)

@app.route("/Query/2")
def Query2():
    return render_template("Query_2.html",)

@app.route("/Query/2/start", methods=("POST",))
def Query_2():
    connection = sqlite3.connect("prodotti.db")
    connection.row_factory = sqlite3.Row
    prodotti = connection.execute("SELECT * FROM prodotti").fetchall()
    connection.close()
    connection = sqlite3.connect("motivi.db")
    connection.row_factory = sqlite3.Row
    motivi = connection.execute("SELECT * FROM motivi").fetchall()
    connection.close()
    start = request.form["trip-start"]
    return render_template("Query_2_start.html", start=start, prodotti=prodotti, motivi=motivi)

@app.route("/soluzione/2", methods=("POST","POST","POST"))
def Query_2_1():
    data_start = request.form["trip-start"]
    data_end = request.form["trip-end"]
    tipo = request.form["prodotto"]
    motivo = request.form["motivo"]
    cursore.execute("SELECT DISTINCT CLIENTE.Nome, CLIENTE.Cognome "
                    "FROM TEXTURE,PRODOTTO,CLIENTE,ORDINE,LINEA_ORDINE "
                    "WHERE TEXTURE.IDProdotto=PRODOTTO.IDProdotto and LINEA_ORDINE.IDOrdine=ordine.IDOrdine "
                    F"AND ordine.IDCliente=CLIENTE.IDCliente and TEXTURE.Motivo='{motivo}' and PRODOTTO.Tipo='{tipo}' "
                    F"AND ordine.DataOrdine between '{data_start}' and '{data_end}';")
    risultati = cursore.fetchall()
    lunghezza = len(risultati) + 1
    return render_template("Soluzione_2.html",lunghezza=lunghezza, start=data_start, end=data_end, tipo=tipo, motivo=motivo, risultati=risultati)

@app.route("/Query/3")
def Query3():
    cursore.execute("SELECT DISTINCT NomeMagazzino "
                    "FROM DISPONIBILITA "
                    "WHERE DISPONIBILITA.IDProdotto = (SELECT IDProdotto FROM MaxID);")
    risultati = cursore.fetchall()
    lunghezza = len(risultati) + 1
    return render_template("Soluzione_3.html", lunghezza=lunghezza, risultati=risultati)


@app.route("/Query/4")
def Query4():
    return render_template("Query_4.html",)

@app.route("/soluzione/4", methods=("POST",))
def Query_4():
    prodotto = int(request.form["prodotto"])
    if prodotto == 1:
        cursore.execute("SELECT IDProdotto "
                        "FROM countProdotto "
                        "WHERE massimo = (SELECT MAX(massimo) "
                        "FROM countProdotto);")
        prodotto="più consegnati"
    elif prodotto == 2:
        cursore.execute("SELECT IDProdotto "
                        "FROM countProdottononconsegnato "
                        "WHERE massimo = (SELECT max(massimo) "
                        "FROM countProdottononconsegnato);")
        prodotto="meno consegnati"
    risultati = cursore.fetchall()
    lunghezza = len(risultati) + 1
    return render_template("Soluzione_4.html",prodotto=prodotto, lunghezza=lunghezza, risultati=risultati)

@app.route("/Query/5")
def Query5():
    return render_template("Query_5.html")

@app.route("/soluzione/5", methods=("POST",))
def Query_5():
    sesso = int(request.form["sesso"])
    if sesso == 1:
        cursore.execute("SELECT DISTINCT LABORATORIO.Nome "
                        "FROM LABORATORIO "
                        "INNER JOIN PRODOTTO "
                        "ON LABORATORIO.IDLaboratorio = PRODOTTO.IDLaboratorio "
                        "WHERE PRODOTTO.IDProdotto LIKE '%0' "
                        "OR PRODOTTO.IDProdotto LIKE '%2' "
                        "OR PRODOTTO.IDProdotto LIKE '%4' "
                        "OR PRODOTTO.IDProdotto LIKE '%6'"
                        "OR PRODOTTO.IDProdotto LIKE '%8' ;")
        sesso="maschili"
    elif sesso == 2:
        cursore.execute("SELECT DISTINCT LABORATORIO.Nome "
                        "FROM LABORATORIO "
                        "INNER JOIN PRODOTTO "
                        "ON LABORATORIO.IDLaboratorio = PRODOTTO.IDLaboratorio "
                        "WHERE PRODOTTO.IDProdotto LIKE '%1' "
                        "OR PRODOTTO.IDProdotto LIKE '%3' "
                        "OR PRODOTTO.IDProdotto LIKE '%5' "
                        "OR PRODOTTO.IDProdotto LIKE '%7' "
                        "OR PRODOTTO.IDProdotto LIKE '%9' ;")
        sesso="femminili"
    risultati = cursore.fetchall()
    lunghezza = len(risultati) + 1
    return render_template("Soluzione_5.html",sesso=sesso, lunghezza=lunghezza, risultati=risultati)

@app.route("/Query/6")
def Query6():
    connection = sqlite3.connect("stati.db")
    connection.row_factory = sqlite3.Row
    stati = connection.execute("SELECT * FROM stati").fetchall()
    connection.close()
    connection = sqlite3.connect("corrieri.db")
    connection.row_factory = sqlite3.Row
    corrieri = connection.execute("SELECT * FROM corrieri").fetchall()
    connection.close()
    return render_template("Query_6.html", stati=stati, corrieri=corrieri)

@app.route("/soluzione/6", methods=("POST","POST"))
def Query_6():
    state=request.form["state"]
    corr=request.form["corr"]
    connection = sqlite3.connect("stati.db")
    connection.row_factory = sqlite3.Row
    stato = connection.execute("SELECT stato FROM stati WHERE id=?", (state,)).fetchall()
    connection.close()
    connection = sqlite3.connect("corrieri.db")
    connection.row_factory = sqlite3.Row
    corriere = connection.execute("SELECT corriere FROM corrieri WHERE id=?", (corr,)).fetchall()
    connection.close()
    cursore.execute("SELECT FATTURA.NFattura, CORRIE.Stato, CORRIE.Corriere "
                    "FROM FATTURA, CORRIE "
                    "WHERE FATTURA.IDOrdine=CORRIE.IDOrdine "
                    F"AND CORRIE.Stato = '{stato[0][0]}' "
                    F"AND CORRIE.Corriere='{corriere[0][0]}';")
    risultati = cursore.fetchall()
    lunghezza=len(risultati)+1
    return render_template("Soluzione_6.html",lunghezza=lunghezza, corriere=corriere[0][0], stato=stato[0][0],risultati=risultati)

@app.route("/Query/7")
def Query7():
    return render_template("Query_7.html")

@app.route("/soluzione/7", methods=("POST","POST"))
def Query_7():
    importo=request.form["Importo"]
    anno=request.form["anno"]
    cursore.execute("SELECT DISTINCT ORDINE.IDOrdine "
                    "FROM ORDINE "
                    "INNER JOIN FATTURA "
                    "ON ORDINE.IDOrdine = FATTURA.IDOrdine "
                    F"WHERE FATTURA.Importo > {importo} "
                    F"AND YEAR(DataOrdine) = {anno};")
    risultati = cursore.fetchall()
    lunghezza=len(risultati)+1
    return render_template("Soluzione_7.html",lunghezza=lunghezza, importo=importo, anno=anno, risultati=risultati)


@app.route("/Query/8")
def Query8():
    return render_template("Query_8.html")

@app.route("/soluzione/8", methods=("POST",))
def Query_8():
    stato=request.form["stato"]
    cursore.execute("SELECT DISTINCT ORDINE.NFattura, ORDINE.IDCliente, Cliente.Nome, CLIENTE.Cognome "
                    "FROM ORDINE, FATTURA, CLIENTE "
                    "WHERE ORDINE.NFattura = FATTURA.NFattura "
                    "AND ORDINE.IDCliente = CLIENTE.IDCliente AND "
                    F"FATTURA.Stato = '{stato}';")
    risultati = cursore.fetchall()
    lunghezza=len(risultati)+1
    return render_template("Soluzione_8.html",lunghezza=lunghezza, stato=stato, risultati=risultati)


@app.route("/Query/9")
def Query9():
    return render_template("Query_9.html")

@app.route("/soluzione/9", methods=("POST",))
def Query_9():
    importo=request.form["Importo"]
    cursore.execute("SELECT Nome, Cognome, COUNT(ORDINE.IDOrdine) "
                    "FROM CLIENTE "
                    "INNER JOIN ORDINE "
                    "ON ORDINE.IDCliente = CLIENTE.IDCliente "
                    "GROUP BY CLIENTE.IDCliente "
                    F"HAVING COUNT(ORDINE.IDOrdine) > {importo};")
    risultati = cursore.fetchall()
    lunghezza=len(risultati)+1
    return render_template("Soluzione_9.html",lunghezza=lunghezza, importo=importo, risultati=risultati)

@app.route("/Query/10")
def Query10():
    return render_template("Query_10.html")

@app.route("/soluzione/10", methods=("POST",))
def Query_10():
    ordine=request.form["ordine"]
    cursore.execute("SELECT COUNT(*) AS Quantità, NomFab "
                    "FROM ACD "
                    "GROUP BY NomFab "
                    F"ORDER BY Quantità {ordine}")
    if ordine=="ASC":
        ordine="crescente"
    elif ordine=="DESC":
        ordine="decrescente"
    risultati = cursore.fetchall()
    lunghezza=len(risultati)+1
    return render_template("Soluzione_10.html",lunghezza=lunghezza, ordine=ordine, risultati=risultati)



@app.route('/Database')
def database():
    connection = sqlite3.connect("ecommerce.db")
    connection.row_factory = sqlite3.Row
    colonne = connection.execute("SELECT * FROM colonne").fetchall()
    connection.close()
    return render_template("Database.html", colonne=colonne)


@app.route('/<dab>/db')
def cliente(dab):
    cursore.execute(F"describe {dab};")
    colonne = cursore.fetchall()
    lunghezza_col = len(colonne) + 1
    cursore.execute(F"SELECT * FROM {dab}")
    risultati = cursore.fetchall()
    lunghezza = len(risultati) + 1
    return render_template("Tabelle.html", risultati=risultati, lunghezza =lunghezza, colonne =colonne, lunghezza_col=lunghezza_col,dab=dab)

@app.route("/<tab>/<idx>/delete", methods=("POST",))
def delete(tab,idx):
    if tab=="CLIENTE":
        cursore.execute(F"DELETE FROM {tab} WHERE IDCliente='{idx}'")
    elif tab=="FABBRICA":
        cursore.execute(F"DELETE FROM {tab} WHERE PartitaIva='{idx}'")
    elif tab=="FATTURA":
        cursore.execute(F"DELETE FROM {tab} WHERE NFattura='{idx}'")
    elif tab=="LABORATORIO":
        cursore.execute(F"DELETE FROM {tab} WHERE IDLaboratorio='{idx}'")
    elif tab=="MAGAZZINO":
        cursore.execute(F"DELETE FROM {tab} WHERE NomeMagazzino='{idx}'")
    elif tab=="MATERIA":
        cursore.execute(F"DELETE FROM {tab} WHERE IDMateria='{idx}'")
    elif tab=="ordine":
        cursore.execute(F"DELETE FROM {tab} WHERE IDOrdine='{idx}'")
    elif tab=="PRODOTTO":
        cursore.execute(F"DELETE FROM {tab} WHERE IDProdotto='{idx}'")
    elif tab=="SHIPMENT":
        cursore.execute(F"DELETE FROM {tab} WHERE IDShipment='{idx}'")
    elif tab=="SPEDIZIONE":
        cursore.execute(F"DELETE FROM {tab} WHERE IDSpedizione='{idx}'")

    connessione.commit()

    return redirect(F"/{tab}/db")


@app.route("/<tab_1>/<idx_1>/<idx_2>/delete", methods=("POST",))
def delete_2(tab_1,idx_1,idx_2):
    if tab_1=="DISPONIBILITA":
        cursore.execute(F"DELETE FROM {tab_1} WHERE NomeMagazzino='{idx_1}' AND IDProdotto='{idx_2}'") #####
    elif tab_1=="LINEA_ORDINE":
        cursore.execute(F"DELETE FROM {tab_1} WHERE IDOrdine='{idx_1}' AND IDProdotto='{idx_2}'") #####
    elif tab_1=="lotto":
        cursore.execute(F"DELETE FROM {tab_1} WHERE PartitaIva='{idx_1}' AND IdMateria='{idx_2}'") ####
    elif tab_1=="TEXTURE":
        cursore.execute(F"DELETE FROM {tab_1} WHERE Motivo='{idx_1}' AND IDProdotto='{idx_2}'") ####
    connessione.commit()
    return redirect(F"/{tab_1}/db")

@app.route("/<dab>/insert", methods=("POST","POST","POST","POST","POST","POST","POST","POST","POST"))
def insert(dab):
    if dab=="CLIENTE":
        IDCliente=request.form["IDCliente"]
        Indirizzo=request.form["Indirizzo"]
        Città=request.form["Città"]
        CAP=request.form["CAP"]
        Email=request.form["Email"]
        Telefono=request.form["Telefono"]
        Nome=request.form["Nome"]
        Cognome=request.form["Cognome"]
        DataNascita=request.form["DataNascita"]
        cursore.execute(F"INSERT INTO CLIENTE VALUES('{IDCliente}','{Indirizzo}','{Città}','{CAP}','{Email}',"
                        F"'{Telefono}','{Nome}','{Cognome}','{DataNascita}');")
    elif dab=="DISPONIBILITA":
        Quanitità=request.form["Quantità"]
        NomeMagazzino=request.form["NomeMagazzino"]
        IDProdotto=request.form["IDProdotto"]
        cursore.execute(F"INSERT INTO disponibilita VALUES('{Quanitità}','{NomeMagazzino}','{IDProdotto}')")
    elif dab=="FABBRICA":
        PartitaIva=request.form["PartitaIva"]
        Nome=request.form["Nome"]
        Telefono = request.form["Telefono"]
        Email = request.form["Email"]
        Via=request.form["Via"]
        NumeroCivico = request.form["NumeroCivico"]
        Città=request.form["Città"]
        Cap=request.form["Cap"]
        cursore.execute(F"INSERT INTO FABBRICA VALUES('{PartitaIva}','{Nome}','{Telefono}','{Email}','{Via}',"
                        F"'{NumeroCivico}','{Città}','{Cap}');")
    elif dab=="FATTURA":
        NFattura=request.form["NFattura"]
        Stato=request.form["Stato"]
        IDOrdine = request.form["Telefono"]
        Importo = request.form["Email"]
        cursore.execute(F"INSERT INTO FATTURA VALUES('{NFattura}','{Stato}','{IDOrdine}','{Importo}');")
    elif dab=="LABORATORIO":
        IDLaboratorio=request.form["IDLaboratorio"]
        Nome = request.form["Nome"]
        Telefono = request.form["Telefono"]
        Email = request.form["Email"]
        Via = request.form["Via"]
        NumeroCivico = request.form["NumeroCivico"]
        Città = request.form["Città"]
        Cap = request.form["Cap"]
        cursore.execute(F"INSERT INTO LABORATORIO VALUES('{IDLaboratorio}','{Nome}','{Telefono}','{Email}','{Via}',"
                        F"'{NumeroCivico}','{Città}','{Cap}');")
    elif dab=="LINEA_ORDINE":
        Quanitità = request.form["Quantità"]
        IDOrdine = request.form["Telefono"]
        IDProdotto = request.form["IDProdotto"]
        cursore.execute(F"INSERT INTO LINEA_ORDINE VALUES('{Quantità}','{IDOrdine}','{IDProdotto}');")
    elif dab=="lotto":
        PartitaIva=request.form["PartitaIva"]
        IdMateria=request.form["IdMateria"]
        cursore.execute(F"INSERT INTO lotto VALUES('{PartitaIva}','{IdMateria}');")
    elif dab=="MAGAZZINO":
        NomeMagazzino=request.form["NomeMagazzino"]
        Telefono = request.form["Telefono"]
        Email = request.form["Email"]
        Via=request.form["Via"]
        NumeroCivico = request.form["NumeroCivico"]
        Città=request.form["Città"]
        Cap=request.form["Cap"]
        cursore.execute(F"INSERT INTO MAGAZZINO VALUES('{NomeMagazzino}','{Telefono}','{Email}','{Via}',"
                        F"'{NumeroCivico}','{Città}','{Cap}');")
    elif dab=="MATERIA":
        IDMateria=request.form["IDMateria"]
        Nome = request.form["Nome"]
        Quantità = request.form["Quantità"]
        Costo = request.form["Costo"]
        IDSpedizione = request.form["IDSpedizione"]
        cursore.execute(F"INSERT INTO MATERIA VALUES('{IDMateria}','{Nome}','{Quantità}','{Costo}',"
                        F"'{IDSpedizione}');")
    elif dab=="ordine":
        IDOrdine = request.form["IDOrdine"]
        DataOrdine = request.form["DataOrdine"]
        IDCliente = request.form["IDCliente"]
        NFattura = request.form["NFattura"]
        IDShipment = request.form["IDShipment"]
        cursore.execute(F"INSERT INTO ordine VALUES('{IDOrdine}','{DataOrdine}','{IDCliente}','{NFattura}',"
                        F"'{IDShipment}');")
    elif dab=="PRODOTTO":
        IDProdotto = request.form["IDProdotto"]
        CostoProdotto = request.form["CostoProdotto"]
        Prezzo = request.form["Prezzo"]
        Tipo = request.form["Tipo"]
        Taglia = request.form["Taglia"]
        IDLaboratorio = request.form["IDLaboratorio"]
        cursore.execute(F"INSERT INTO PRODOTTO VALUES('{IDProdotto}','{CostoProdotto}','{Prezzo}','{Tipo}','{Taglia}',"
                        F"'{IDLaboratorio}');")
    elif dab=="SHIPMENT":
        IDShipment = request.form["IDShipment"]
        Corriere = request.form["Corriere"]
        Stato = request.form["Stato"]
        IDOrdine = request.form["IDOrdine"]
        cursore.execute(F"INSERT INTO SHIPMENT VALUES('{IDShipment}','{Corriere}','{Stato}','{IDOrdine}');")
    elif dab=="SPEDIZIONE":
        IDSpedizione = request.form["IDSpedizione"]
        Quantità=request.form["Quantità"]
        Corriere = request.form["Corriere"]
        Stato = request.form["Stato"]
        IDLaboratorio = request.form["IDLaboratorio"]
        cursore.execute(F"INSERT INTO SPEDIZIONE VALUES('{IDSpedizione}','{Quantità}','{Corriere}','{Stato}','{IDLaboratorio}');")
    elif dab=="TEXTURE":
        Motivo=request.form["Motivo"]
        IDProdotto=request.form["IDProdotto"]
        cursore.execute(F"INSERT INTO TEXTURE VALUES('{Motivo}','{IDProdotto}');")
    connessione.commit()
    return redirect(F"/{dab}/db")


if __name__ == "__main__":
    app.run(debug=True, port=5000)


# @app.errorhandler(404)
# def page_not_found(error):
#     return render_template('error404.html'), 404
#
# def get_page(id):
#     page = db.get(id)
#     if page == None:
#          # se non trovo la pagina errore 404
#         return page_not_found(None)
#     # recupero il menu
#     menu = db.menu()
#     # faccio il render
#     return render_template("Schemi.html", menu=menu, page=page)
#
# # definisco la prima route, home, caricherà la pagina con id=0
# @app.route("/")
# def main():
#     return get_page(0)
#
#
# # aggiungo una nuova route per caricare le altre pagine nella forma /pagina/2
# @app.route("/pagina/<int:id>")
# def pagina(id):
#     return get_page(id)


