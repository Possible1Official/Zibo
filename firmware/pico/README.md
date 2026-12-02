# Pico firmware

For now, [main.py](main.py) just checks that the CM5 can talk to the Pico. Send `PING`, `STATUS` or `HELP` over serial at 115200 baud, with a newline after each command.

There's no motor control yet. I've only checked this in a simulated serial test, so leave the servos unplugged for the first hardware test.
