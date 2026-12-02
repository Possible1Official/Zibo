from machine import Pin, UART
from time import sleep_ms

servo_enable = Pin(6, Pin.OUT, value=0)
host = UART(1, baudrate=115200, tx=Pin(4), rx=Pin(5))

line = bytearray()
too_long = False
pings = 0

while True:
    ch = host.read(1) if host.any() else None
    if not ch:
        sleep_ms(1)
    elif ch == b"\n":
        if not too_long:
            command = bytes(line)
            if command.endswith(b"\r"):
                command = command[:-1]
            if command == b"PING":
                pings = (pings + 1) % 10000
                host.write(b"ZIBO OK\n")
            elif command == b"STATUS":
                host.write(("MODE=DIAGNOSTIC GP6_COMMAND=LOW PINGS=%d\n" % pings).encode())
            elif command == b"HELP":
                host.write(b"PING STATUS HELP\n")
        line = bytearray()
        too_long = False
    elif not too_long:
        if len(line) < 7:  # status plus optional carriage return
            line.extend(ch)
        else:
            too_long = True
