import socket
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP, AES
from Crypto.Random import get_random_bytes

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 12345))
pub_key = RSA.import_key(client.recv(1024))
aes_key = get_random_bytes(16)
client.send(PKCS1_OAEP.new(pub_key).encrypt(aes_key))
cipher_aes = AES.new(aes_key, AES.MODE_EAX)
ciphertext, tag = cipher_aes.encrypt_and_digest(b"Hello Server - AES RSA OK!")
client.send(cipher_aes.nonce)
client.send(ciphertext)
client.close()