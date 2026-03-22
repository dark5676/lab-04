import socket
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP, AES

key = RSA.generate(2048)
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 12345))
server.listen(1)
print("Server dang doi ket noi...")
conn, addr = server.accept()
conn.send(key.publickey().export_key())
enc_aes_key = conn.recv(256)
cipher_rsa = PKCS1_OAEP.new(key)
aes_key = cipher_rsa.decrypt(enc_aes_key)
nonce = conn.recv(16)
ciphertext = conn.recv(1024)
cipher_aes = AES.new(aes_key, AES.MODE_EAX, nonce=nonce)
print(f"Tin nhan nhan duoc: {cipher_aes.decrypt(ciphertext).decode()}")
conn.close()