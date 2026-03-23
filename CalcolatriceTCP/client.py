# Client
import socket
import json

HOST = '127.0.0.1' # Indirizzo del server
PORT = 65432 # Porta usata dal server

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock_service:
  sock_service.connect((HOST, PORT))

  primoNumero = float(input("Inserisci il primo numero: "))
  operazione = input("Inserisci l'operazione (simbolo): ")
  secondoNumero = float(input("Inserisci il secondo numero: "))
  data = {"primoNumero":primoNumero,
               "operazione":operazione,
               "secondoNumero":secondoNumero
               }
  data = json.dumps(data)
  sock_service.sendall(data.encode())
  print(f'Messaggio inviato al server: {data}')
  data = sock_service.recv(1024) #dimensione massima dei dati ricevibili in una sola volta

  print(f'Messaggio ricevuto dal server: {data.decode()}')

