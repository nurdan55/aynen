import bcrypt
pw = input('Yeni admin parolasını gir: ').strip().encode('utf-8')
h = bcrypt.hashpw(pw, bcrypt.gensalt())
print(h.decode())
