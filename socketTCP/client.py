# Client
import socket

HOST = '127.0.0.1' # Indirizzo del server
PORT = 65432 # Porta usata dal server

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock_service:
  sock_service.connect((HOST, PORT))
  sock_service.sendall(b'Hello, world') # invio in byte
  data = sock_service.recv(1024) #dimensione massima dei dati ricevibili in una sola volta

# socket chiusa automaticamente
print('Received', data.decode())