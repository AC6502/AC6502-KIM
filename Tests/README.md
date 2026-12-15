# Checking the KIM

Two scripts check the KIM: one the KIM Board's logic as it is drawn, one a built KIM over its serial port. Run them
from the repository's top folder.

## Checking the schematics
`check-schematics.mjs`

This script checks the KIM Board's logic by evaluating its netlist, not by reading the gates. It checks Rev 1.1 and Rev 1.0. It is built on the ACE's checker, written after the ACE's banked RAM latches were wrong twice and both times looked right on paper. It asks KiCad for the KIM Board's netlist, builds the glue logic from the gates it finds there, and drives every address, as a read and as a write, with `PHI2` high and low, the KIM enable jumper fitted and open, a cartridge in the card slot and out, and the IO ENABLE switches all on and then each one off. That is 9,437,184 bus states. A net that nothing drives counts as a failure, so a missing wire fails too.

It checks:

- the memory map in the KIM enable jumper's table, with the jumper in both positions;
- that at most one chip drives the data bus on any read, except with the jumper set to KIM and a cartridge in;
- that the PIA and the KC Monitor's ROM are never selected with the jumper set to BASIC, and that a cartridge pulling `HRDB` low never pulls `KIMB` low;
- that the ACIA is selected only at `$9000–$93FF`, and only with IO ENABLE switch 5 on;
- that each select on the breadboard headers is low only in its own 1KB window;
- that the CPU, the PIA and the ACIA run from the 1 MHz oscillator;
- one 10kΩ pull-up on each shared line, `SOB` tied to VCC, and `RESB` pulled low only by the reset transistor;
- that the PIA's `CB1` and `CB2` are joined and held high by one 10kΩ pull-up.

Run it after any change to the KIM Board's schematic:

```sh
node Tests/check-schematics.mjs
```

It needs Node.js and KiCad's `kicad-cli`, which it finds on the `PATH`, at the macOS default location, or through a `KICAD_CLI` environment variable. It takes about a minute for the two revisions, prints `ok` or `FAIL` for each check, and exits non-zero on a failure. It takes another schematic's path as an argument, for checking a modified copy with Rev 1.1's rules.

## Driving a KIM over serial
`kimctl.mjs`

This script drives a KIM from a computer over the KIM's own serial port, through the KC Monitor's Wozmon-compatible
console at 19200 8-N-1. It reads and writes memory, runs a program, checks the vectors, `HW_PRESENT` and both ROMs
against their files, and builds, loads and runs AC6502-ASM's KIM programs. With `--emu` it runs the same session on a
headless [KIMULATOR](https://github.com/AC6502/AC6502-KIMULATOR), and `compare` runs it on both side by side, so a
difference between them is a difference in the machines rather than in the test.

```sh
node Tests/kimctl.mjs info
node Tests/kimctl.mjs compare
```

The top of the script lists its commands and options. For a KIM on a 2 MHz oscillator, give `compare` the option
`--freq 2`, so the KIMULATOR runs at the same clock. Without it, the KIMULATOR runs at 1 MHz, and a program whose delays
end sooner on the faster machine shows up as a difference. It can't see the LED latch or the LCD, or press a key, so
those are still checked by eye and by hand.
