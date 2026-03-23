# Server
import socket
import json

# Configurazione server
IP = '127.0.0.1'
PORTA = 65432
DIM_BUFFER = 1024 

# Creazione socket del server con costrutto with
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock_server:

  # Binding della socket della porta specificata
  sock_server.bind((IP, PORTA))

  # Mette socket in ascolto per connessioni in ingresso
  sock_server.listen()

  print(f"Server in ascolto su {IP}:{PORTA}...")

  # Loop principale del server
  while True:
    # accetta le connessioni
    sock_service, address_client = sock_server.accept()
    with sock_service as sock_client:
      # leggi i dati inviati dal client
      dati = sock_client.recv(DIM_BUFFER)
      if not dati:
          break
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
