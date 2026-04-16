from csv import reader
import string
import random
import mysql.connector


def csvdriver(file):
    with open(file) as csvfile:
        csv_reader = reader(csvfile)
        list_reader = list(csv_reader)
        return list_reader


def csvdriverrandom(file):
    with open(file) as csvfile:
        csv_reader = reader(csvfile)
        list_reader = list(csv_reader)
        ret = random.choice(list_reader)
        return ret[0]

def random_id(length,typ):
    number = string.digits
    alpha = string.ascii_letters
    alpha_number = string.ascii_letters + string.digits
    id = ''
    if typ==0:
        for i in range(0,length):
            id += random.choice(number)
        return id
    
    elif typ==1:
        for i in range(0,length):
            id += random.choice(alpha)
        return id
    elif typ==2:
        for i in range(0,length):
            id += random.choice(alpha_number)
        return id

def decimale(n,m):
    number = '9'
    for e in range(n-1):
        number += '9'
    ret = round(random.uniform(0,int(number)), m)
    return ret

def multivalore(l):
    ret = l[random.randint(1,len(l)-1)]
    return ret

def randomdate(data,data1):
    anno = int(data[0:4])

    if data[5:7] == "01":
        mese = 1
    elif data[5:7] == "02":
        mese = 2
    elif data[5:7] == "03":
        mese = 3
    elif data[5:7] == "04":
        mese = 3
    elif data[5:7] == "05":
        mese = 5
    elif data[5:7] == "06":
        mese = 6
    elif data[5:7] == "07":
        mese = 7
    elif data[5:7] == "08":
        mese = 8
    elif data[5:7] == "09":
        mese = 9
    else:
        mese = int(data[5:7])

    if data[8:10] == "01":
        giorno = 1
    elif data[8:10] == "02":
        giorno = 2
    elif data[8:10] == "03":
        giorno = 3
    elif data[8:10] == "04":
        giorno = 3
    elif data[8:10] == "05":
        giorno = 5
    elif data[8:10] == "06":
        giorno = 6
    elif data[8:10] == "07":
        giorno = 7
    elif data[8:10] == "08":
        giorno = 8
    elif data[8:10] == "09":
        giorno = 9
    else:
        giorno = int(data[8:10])

    anno1 = int(data1[0:4])

    if data1[5:7] == "01":
        mese1 = 1
    elif data1[5:7] == "02":
        mese1 = 2
    elif data1[5:7] == "03":
        mese1 = 3
    elif data1[5:7] == "04":
        mese1 = 3
    elif data1[5:7] == "05":
        mese1 = 5
    elif data1[5:7] == "06":
        mese1 = 6
    elif data1[5:7] == "07":
        mese1 = 7
    elif data1[5:7] == "08":
        mese1 = 8
    elif data1[5:7] == "09":
        mese1 = 9
    else:
        mese1 = int(data1[5:7])

    if data1[8:10] == "01":
        giorno1 = 1
    elif data1[8:10] == "02":
        giorno1 = 2
    elif data1[8:10] == "03":
        giorno1 = 3
    elif data1[8:10] == "04":
        giorno1 = 3
    elif data1[8:10] == "05":
        giorno1 = 5
    elif data1[8:10] == "06":
        giorno1 = 6
    elif data1[8:10] == "07":
        giorno1 = 7
    elif data1[8:10] == "08":
        giorno1 = 8
    elif data1[8:10] == "09":
        giorno1 = 9
    else:
        giorno1 = int(data1[8:10])

    if anno == anno1:
        ranno = anno
        if mese == mese1:
            rmese = mese
            if giorno == giorno1:
                rgiorno = giorno
            else:
                rgiorno = random.randrange(giorno, giorno1)
        else:
            rmese = random.randrange(mese, mese1)
            if rmese == 2:
                if rmese == mese:
                    rgiorno = random.randrange(giorno, 28)
                elif rmese == mese1:
                    rgiorno = random.randrange(1, giorno)
                else:
                    rgiorno = random.randrange(1, 28)
            elif rmese == 4 or rmese == 6 or rmese == 9 or rmese == 1:
                if rmese == mese:
                    rgiorno = random.randrange(giorno, 30)
                elif rmese == mese1:
                    rgiorno = random.randrange(1, giorno)
                else:
                    rgiorno = random.randrange(1, 30)
            else:
                if rmese == mese and rmese == mese1:
                    rgiorno = random.randrange(giorno, giorno1)
                else:
                    if rmese == mese1:
                        rgiorno = random.randrange(1, giorno)
                    if rmese == mese:
                        rgiorno = random.randrange(giorno, 31)
                    else:
                        rgiorno = random.randrange(1, 31)
    else:
        ranno = random.randrange(anno, anno1)
        same = 0
        if ranno == anno:
            rmese = random.randrange(mese, 12)
            same = 1
        elif ranno == anno1:
            rmese = random.randrange(1, mese1)
            same = 2
        else:
            rmese = random.randrange(1, 12)

        if rmese == 2:
            if rmese == mese and same == 1:
                rgiorno = random.randrange(giorno, 28)
            elif rmese == mese1 and same == 2:
                rgiorno = random.randrange(1, giorno)
            else:
                rgiorno = random.randrange(1, 28)
        elif rmese == 4 or rmese == 6 or rmese == 9 or rmese == 1:
            if rmese == mese and same == 1:
                rgiorno = random.randrange(giorno, 30)
            elif rmese == mese1 and same == 2:
                rgiorno = random.randrange(1, giorno)
            else:
                rgiorno = random.randrange(1, 30)
        else:
            if rmese == mese and same == 1:
                rgiorno = random.randrange(giorno, 31)
            elif rmese == mese1 and same == 2:
                rgiorno = random.randrange(1, giorno)
            else:
                rgiorno = random.randrange(1, 31)

    out = ""
    out += f"{ranno}"
    out += "-"

    if rmese == 1:
        out += "01"
    elif rmese == 2:
        out += "02"
    elif rmese == 3:
        out += "03"
    elif rmese == 4:
        out += "04"
    elif rmese == 5:
        out += "05"
    elif rmese == 6:
        out += "06"
    elif rmese == 7:
        out += "07"
    elif rmese == 8:
        out += "08"
    elif rmese == 9:
        out += "09"
    else:
        out += f"{rmese}"

    out += "-"

    if rgiorno == 1:
        out += "01"
    elif rgiorno == 2:
        out += "02"
    elif rgiorno == 3:
        out += "03"
    elif rgiorno == 4:
        out += "04"
    elif rgiorno == 5:
        out += "05"
    elif rgiorno == 6:
        out += "06"
    elif rgiorno == 7:
        out += "07"
    elif rgiorno == 8:
        out += "08"
    elif rgiorno == 9:
        out += "09"
    else:
        out += f"{rgiorno}"

    return out

def values(csv):
    values=[]
    for ele in range(0,len(csv)):
        if isinstance(csv[ele], int):
            values.append(str(random.randrange(1,int(csv[ele]))))

        elif isinstance(csv[ele], list):
            if csv[ele][0]==0:
                values.append(random_id(csv[ele][1],csv[ele][2]))
            elif csv[ele][0]==1:
                values.append(decimale(csv[ele][1],csv[ele][2]))
            elif csv[ele][0]==2:
                values.append(multivalore(csv[ele]))
            elif csv[ele][0]==3:
                values.append(randomdate(csv[ele][1],csv[ele][2]))

        else:
            values.append(csvdriverrandom(csv[ele]))
    return values


conn=int(input("0 Se i dati che verranno generati dovranno essere caricati direttamente su mysql\n"
                   "1 Se si vuole solo visualizzare il codice da inserire su mysql:\n"))
print()
if conn==0:
    print("!!!ATTENZIONE!!!")
    print(
        "PER LA CORRETTA ESECUZIONE DEL SEGUENTE PROGRAMMA BISOGNA AVER INSTALLATO IL PACCHETTO 'mysql-connector-python'")
    print()

    host = str(input("Inserire localhost: "))
    user = str(input("Inserire nome utente: "))
    password = str(input("Inserire password: "))
    db = str(input("Inserire nome del db: "))
    print()
    try:
        connessione = mysql.connector.connect(host=host, user=user, password=password, db=db)
        print("Connessione avvenuta con successo \n")
    except mysql.connector.Error as e:
        print("Errore durante la connessione con MySQL", e)
    cursore = connessione.cursor()


cicle=1
while cicle!=0:
    who=int(input("0 Se si vuole fare un 'INSERT INTO', 1 se si vuole fare un 'UPDATE' "))
    nome=input("-Nome tabella: ")
    numero = int(input("\n-Numero di colonne: "))
    lista = []
    for i in range(0, numero):
        lista.append(input(f'\n-Nome colonna {i + 1}: '))
    if who==0:

        righe=int(input("\n-Specificare il numero di righe da generare: "))

        csv=[]
        for elemento in lista:
            a=int(input(f"\n-0 se la colonna \'{elemento}\' è numerica,\n 1 se è un csv, \n 2 se è un id,"
                        f"\n 3 se è un decimale,\n 4 se è un multivalore(personalizzato),"
                        f"\n 5 se è una data: "))

            if a==0:
                csv.append(int(input(f'\n-Specificare il range di numeri casuali: ')))

            elif a==1:
                csv.append(input(f'\n-Specificare csv: '))

            elif a==2:
                l=[0]
                l.append(int(input(f'\n-Specificare lunghezza id: ')))
                l.append(int(input(f'\n-Specificare tipo id:\n0 solo numeri,\n1 solo lettere,\n2 alfanumerico: ')))
                csv.append(l)

            elif a==3:
                l=[1]
                l.append(int(input(f"\n-Specificare numero di interi: ")))
                l.append(int(input(f"\n-Specificare numero di decimali ")))
                csv.append(l)

            elif a==4:
                l=[2]
                stringhe=int(input(f"\n-Specificare numero di stringhe casuali da generare: "))
                for e in range(0,stringhe):
                    l.append(str(input(f"Stringa numero {e+1}: ")))
                csv.append(l)
            else:
                l=[3]
                data = str(input("Inserire data di start nel seguente formato AAAA-MM-GG:"))
                data1 = str(input("Inserire data di end nel seguente formato AAAA-MM-GG:"))
                l.append(data)
                l.append(data1)
                csv.append(l)
    elif who==1:
        csv=csvdriver(input("Inserire csv di SET:"))
        csv1=csvdriver(input("Inserire csv di WHERE:"))

    if who == 0:
        for e in range(0,righe):
            out=(f"insert into {nome} ({(', '.join(lista))}) values {tuple(values(csv))};")
            print(out)
            if conn==0:
                cursore.execute(f"{out}")
                connessione.commit()
        if conn == 0:
            print("I DATI SONO STATI INSERITI CORRETTAMENTE")

    elif who==1:
        for i in range(len(csv)):
            out=(f"UPDATE {nome} SET {lista[0]} = \'{csv[i][0]}\' WHERE {lista[1]} = \'{csv1[i][0]}\';")
            print(out)
            if conn == 0:
                cursore.execute(f"{out}")
                connessione.commit()
        if conn == 0:
            print("I DATI SONO STATI AGGIORNATI CORRETTAMENTE")

    print()
    print("DIGITA 0 SE VUOI CHIUDERE IL PROGRAMMA")
    print("DIGITA 1 SE VUOI CONTINUARE A GENERARE DATI")
    cicle=int(input())
    print()
    if cicle==0:
        if conn==0:
            cursore.close()
            connessione.close()
            print("Connessione MySQL chiusa")
        print("PROGRAMMA TERMINATO")













