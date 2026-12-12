import socket

target_host="127.0.0.1"
target_port=9998

#create object
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#conectar cliente
client.connect((target_host, target_port))

#send data
client.sendall(b"GET  / HTTP/1.1\r\nHost: Connection accepted\r\n\r\n")

#receive data
response = client.recv(4096)

print(response.decode())
client.close()