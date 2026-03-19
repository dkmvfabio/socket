import socket
import json


SERVER_IP = "127.0.0.1"
SERVER_PORT = 5005
BUFFER_SIZE = 1024

# Creazione del socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((SERVER_IP, SERVER_PORT))

print("Server in attessa di messaggi...")

while True:
  # Ricezione dei dati dal Client
  data, addr = sock.recvfrom(BUFFER_SIZE)
  print(f"Messaggio ricevuto dal client {addr}:{data.decode()}")
  if not data:
    break
  data = data.decode()
  data = json.loads(data)
  primoNumero = data["primoNumero"]
  operazione = data["operazione"]
  secondoNumero = data["secondoNumero"]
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

  
  # Invio di una risposta al client
  reply = risultato
  sock.sendto(str(reply).encode("UTF-8"), addr)