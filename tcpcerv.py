import socket
import threading
from idlelib.rpc import request_queue

from tcpclient import client

IP='0.0.0.0/0'
ports= range(1,1025)
def main():
     server=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
     server.bind((IP, ports))
     server.listen(5)
     print(f'[*] Listening on {IP}:{ports}')
     while True:
         client, address=server.accept()
         print(f'[*] Accepted connection from {address[0]}:{address[1]}')
         client_handler=threading.Thread(target=handle_client, args=(client,))
         client_handler.start()
def hendle_client(client_socket):
     with client_socket as sock:
         request=sock.recv(1024)
         print(f'[*] Received: {request.decode("urf-8")}')
         sock.send(b'ACK')
if _name_ =='_main_':
    main()
