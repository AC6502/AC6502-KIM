# 2027-01-01: the four-board KIM at 2 MHz with the good can

The question (issue #4): was the bad 2 MHz can the whole cause of the failures of 2026-12-15? Of two cans marked alike,
the one with the owner's mark is bad and the unmarked one is good (AC6502-VCS issue #7).

## The rules, written before any run

The setup is the one that failed: the Hitachi in the Main Board, the Serial Card on the Backplane Helper, 2 MHz.
"Stopped" means serial went silent for 3 minutes. It doesn't say whether the CPU or the serial path stopped.

Every `ramwrites` run is also a check of the clock: a progress line about every 32 s is 2 MHz, about every 64 s is 1 MHz.
A run at the wrong clock doesn't count.

| Step | Setup | Run | Clean if | Not clean if |
|---|---|---|---|---|
| 1 | The unmarked can, the Keypad Card out | `ramwrites` ×1 | It finishes: 64 passes, 0 wrong, the code sum intact | It stops, or reports any wrong byte or code sum |
| 2 | The unmarked can, the Keypad Card in | `kimctl compare --freq 2` ×1 | 0 differences from the KIMulator; KillTheBit's and Dice's images intact | Any difference that isn't explained by the ROM image given |
| 3 | The marked can, the Keypad Card out | `ramwrites` ×1 | as step 1 | as step 1 |

What the results mean:

- Steps 1 and 2 clean, step 3 not clean: the can was the cause. Issue #4 closes.
- Step 1 or 2 not clean: the good can fails too. Stop there; the can isn't the whole cause.
- All three clean: the fault didn't come back, so nothing is shown about the can. Something else has changed since
  2026-12-15, and the setup is compared with that day's before anything more runs.
- A failed load, before the program starts, counts for nothing: reset and run again.

## What happened

The owner agreed to run both `ramwrites` before the `compare`, to save a swap of the Keypad Card, and to leave out
`romreads`. So the order was step 1, step 3, step 2. That also puts the good can back at the end.

Before the swap to 2 MHz, BIOS 1.9 answered at BASIC's prompt at 1 MHz (`PRINT 6*7;FRE(0)` gave `42 30718`): its first
start in this machine.

| Order | Can | Keypad Card | Run | Result |
|---|---|---|---|---|
| 1 | The unmarked one | out | `ramwrites` | Clean: 64 passes, 0 wrong, the code sum intact, a line every 32 s |
| 2 | The marked one | out | `ramwrites` | Stopped: the banner, then nothing for 3 minutes, as on 2026-12-15 |
| 3 | The unmarked one | in | `kimctl compare --freq 2` | 0 differences; KillTheBit's and Dice's images intact |

By the rules above, the can was the cause. Against 2026-12-15 the BIOS is 1.9 in place of 1.8, but the marked can still
fails on 1.9, so the BIOS isn't what cured it.

## As the machine is kept

Afterwards the owner fitted the 1 MHz can and an Alliance AS6C62256, which both stay in this KIM. `kimctl compare` at 1 MHz
against KIMULATOR 1.6.0: 0 differences, both ROMs as their files (`compare-1mhz-alliance.*`). It is a check that the
machine works, not a measure of the Alliance's read fault.
