# Server TCP multihread che accetta connessioni da più client e calcola risultati di operazioni aritmetiche

import socket
import json
from threading import Thread

# Funzione eseguita in un thread per ogni client connesso
def ricevi_comandi(sock_service, address_client):
    with sock_service as sock_client:
      # leggi i dati inviati dal client
      dati = sock_client.recv(DIM_BUFFER)
      if not dati:
         return
      dati = dati.decode()
      dati = json.loads(dati)

      primoNumero = dati["primoNumero"]
      operazione = dati["operazione"]
      secondoNumero = dati["secondoNumero"]
      if operazione == "+":
          risultato = primoNumero+secondoNumero
      elif operazione == "-":
          risultato = primoNumero-secondoNumero
      elif operazione == "*":
          risultato = primoNumero*secondoNumero
      elif operazione == "/":
          risultato = primoNumero/secondoNumero
      else:
          risultato = "Operatore non valido!"

      # Stampa il messaggio ricevuto e invia risposta al client
      reply = risultato
      sock_client.sendall(str(risultato).encode())

def ricevi_connessioni(sock_listen):
    sock_service, address_client = sock_listen.accept() # accetta la connessione da un client
    try:
        #avvia nuovo thread per gestire i comandi client
        Thread(target= ricevi_comandi, args=(sock_service, address_client)).start()
    except Exception as e:
        print(e) #Errori durante la creazione

def avvia_server(indirizzo, porta):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock_server:
        # imposta opzione per riutilizzare la porta dopo riavvio del server
        sock_server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        #associa il server all'indirizzo e porta
        sock_server.bind((indirizzo, porta))

        # mette server in ascolto con massimo 5 connessioni
        sock_server.listen(5)

        # ciclo infinito per gestire connessioni multime
        print(f" ---- Server in ascolto su {indirizzo}:{porta} ---- ")
        while True:
            ricevi_connessioni(sock_server)
            

# Main
# Conf. Server
IP = "127.0.0.1"
PORTA = 22224
DIM_BUFFER = 1024

avvia_server(IP, PORTA)