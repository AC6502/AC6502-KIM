# The KIM's firmware

The firmware for the KIM's keypad, built with [cc65](https://cc65.github.io/). The ROM is [AC6502-BIOS](https://github.com/AC6502/AC6502-BIOS).

## KC Monitor
[`KC Monitor/`](KC%20Monitor/)

The **KC Monitor** is a 6502 assembly language cartridge ROM for the KIM system. It burns to the Keypad Card's AT28C64 and turns the card into a KIM-1-style hex monitor: browse and edit memory and execute code from the 24-key keypad and 16×2 LCD, with a concurrent Wozmon-compatible serial monitor over the Serial Card when one is fitted. See [Firmware/KC Monitor/README.md](KC%20Monitor/README.md).

It is the only firmware in this repository — the Keypad Helper and Keypad LCD Helper are hardware-only boards and run no code.
