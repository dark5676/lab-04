import hashlib
text = input("Nhap chuoi van ban: ")
print(f"MD5: {hashlib.md5(text.encode()).hexdigest()}")
print(f"SHA-256: {hashlib.sha256(text.encode()).hexdigest()}")