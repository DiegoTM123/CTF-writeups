from libdebug import debugger
import string

CALL_ADDR = 0x19C3
LENGTH = 37

flag = list("A" * LENGTH)
d = debugger("./provola")

for pos in range(LENGTH):
    for c in string.printable:
        attempt = flag[:]
        attempt[pos] = c
        guess = "".join(attempt).encode()

        r = d.run()
        bp = d.breakpoint(CALL_ADDR, file="binary", hardware=True)
        d.cont()
        r.sendline(guess)

        count = 0
        while True:
            d.wait()
            if bp.address != d.regs.rip:
                break
            count += 1
            d.cont()
        d.kill()

        if count > pos + 1:
            flag[pos] = c
            print("".join(flag))
            break

d.terminate()
print("FLAG:", "".join(flag))