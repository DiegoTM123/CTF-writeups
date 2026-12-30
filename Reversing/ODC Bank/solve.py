import hashlib

with open("reversing101", "rb") as f:
    data = f.read()

table = data[0x3020:0x3020 + 160]
expected = [table[i * 16:(i + 1) * 16] for i in range(10)]

for i in range(10):
    for balance in range(13001):
        digest = hashlib.md5(str(balance).encode()).digest()
        if digest == expected[i]:
            print("Account", i + 1, "->", balance)