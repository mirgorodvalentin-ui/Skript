import socket



target_host=
    target_port=

client=socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

client.sendto(b"",(target_host,target_port))

data, addr=client.recvfrom(4096)

print(data.decode())
client.close()