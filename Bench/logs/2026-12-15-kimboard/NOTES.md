# 2026-12-15: the first KIM Board, notes made at the bench

The forge runs (`romreads`, `ramwrites`) wrote their own files here. The `kimctl` runs, all with J1 at KIM and the
serial cable on J2 through the FTDI adapter, are these:

| Files | Clock | What | Result |
|---|---|---|---|
| `info.*` | 1 MHz | `kimctl info` | Vectors `E527`/`E000`/`E52A`, `HW_PRESENT` `$10`, both ROMs match their files |
| `compare.*` | 1 MHz | `kimctl compare` against KIMULATOR 1.5.1 | 0 differences, all 17 programs |
| `compare-2mhz.*` | 2 MHz | `kimctl compare`, the KIMULATOR at 1 MHz | 4 differences, all from the clocks not matching (below) |
| `programs-2mhz-run2.*`, `-run3.*` | 2 MHz | `kimctl programs` | The same as the machine's side of `compare-2mhz` |
| `compare-2mhz-freq2.*` | 2 MHz | `kimctl compare --freq 2` | 0 differences |

**Serial was silent at first.** `kimctl info` and a plain termios probe both got nothing back. The KIM Board's J3, CTS
EN, had its shunt on pins 1–2, which takes the ACIA's `CTS` from the cable; the FTDI adapter doesn't raise it, so the
R6551 kept its transmitter off. On pins 2–3 (ground, as the build guide says) serial worked at once. The netlist
confirms the guide: pin 1 is `CTSIN` from the MAX232, pin 2 the ACIA's `CTSB`, pin 3 `GND`. Rev 1.0's silkscreen
at J3 shows only `J3`, `CTS EN` and the pin 1 mark.

**The 2 MHz differences with the KIMULATOR at 1 MHz.** kimctl gives each program a fixed time before ESC.
HelloKim and Shadow are written to return; at 2 MHz their delays end inside that time, so they returned, and
HelloKim's last line, `BIOS v1.8` from `KernalVersion`, came out. BitRally keeps its state in its own image: the
bytes that changed were `Counter`, `SweepVal` and `SweepDir` (`$0959`–`$095B`). kimctl's `--freq` option, added the
same day, runs the KIMULATOR at the machine's clock, and with it the board compares with 0 differences.
