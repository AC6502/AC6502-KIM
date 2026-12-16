# 2026-12-15: today's KIM, notes made at the bench

Today's KIM is the four-board build: the VCS Main Board, the Backplane Helper with the Serial Card, the Keypad Card
with its helpers. AC6502-KIM issue #4 holds the fault this session found, with each step's decision rule.

## The kimctl runs (the Keypad Card in)

| Files | Clock, RAM | What | Result |
|---|---|---|---|
| `compare-1mhz.*` | 1 MHz, the Alliance (the 2039) | `kimctl compare` against KIMULATOR 1.5.1 | 0 differences; vectors `E527`/`E000`/`E52A`, `HW_PRESENT` `$10`, both ROMs as their files |
| `compare-2mhz-freq2.*` | 2 MHz, the Hitachi | `kimctl compare --freq 2` | 2 differences: Dice's and KillTheBit's images changed on the machine only |
| `single-runs.txt` | 2 MHz, the Hitachi | each program alone, its image read back twice | KillTheBit `$083B` `$80`→`$FF` every run; Dice `$083A` `$8D`→`$FF` every run, and after a reset also `$0804` `$A5`→`$00` |

Both reads of an image always agreed, so the bytes were stored wrong. BitRally's changed image is its own variables,
as on the KIM Board the same day.

Before the Hitachi went in, the owner tried the 2 MHz oscillator with the Alliance: the machine didn't start cleanly
and the LCD showed wrong characters. Nothing was run. The owner had never seen that before the W65C21S went in.

**`zp-write-test.txt` doesn't count.** Just before it, a `kimctl write 0000 00` changed the Kernal's pointers at
`$0000`; the machine was reset before every later run.

## `ramwrites` at 2 MHz with the Hitachi (the Keypad Card out, BASIC on serial)

`romreads` read 0 misses in both its runs. A stopped `ramwrites` printed its banner and then nothing for 3 minutes,
where a healthy run prints a line every 32 s; the next run needed a reset.

| Setup | Supply | `ramwrites` |
|---|---|---|
| The Serial Card on the Helper; the ribbon to the Helper and the breadboard | a USB supply | stopped, stopped |
| The same | a USB-C power bank, another cable | stopped, stopped (one more attempt found the machine hung and didn't load) |
| The ribbon off; the Serial Card in the Main Board's own slot | the original USB-C supply, from here on | completed, completed |
| The ribbon to the Helper only; the Serial Card on the Helper | | stopped, stopped |
| The Serial Card in the Main Board's slot; the ribbon and an empty Helper connected | | completed, completed |
| The Serial Card on the Helper again | | stopped, stopped |
| The ribbon's breadboard end back in, a 10 µF across VCC and GND on the breadboard | | stopped, stopped |

The Main Board's card slot (J9) and the Helper's (J1, through the ribbon from J10 to J3) carry the same signal on
every pin, from the Rev 1.0 netlists. "Stopped" is serial going silent: a hung CPU and a dead serial path look the
same from here.
