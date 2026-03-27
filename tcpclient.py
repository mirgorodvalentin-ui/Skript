import socket
from http.client import responses

target_host=
target_port=

client=socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((target_host, target_port))

client.send(b"")

response=client.recv(4096)

print((response.decode()))
client.close()
