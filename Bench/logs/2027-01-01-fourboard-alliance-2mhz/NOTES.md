# 2027-01-01: the four-board KIM at 2 MHz with the Alliance and the good can

A bench record, at the owner's word: the KIM's earlier 2 MHz runs with an Alliance AS6C62256 (2026-11-10, and the start-up
of 2026-12-15 that showed wrong characters) used the 2 MHz can since found bad.

## How the results are read, written before any run

The setup is the morning's: the Serial Card on the Backplane Helper, the unmarked can. Only the RAM differs from the runs
that were clean with the Hitachi.

| Run | Keypad Card | What it shows |
|---|---|---|
| `kimctl compare --freq 2` ×1 | in | Whether the machine starts and runs programs as the KIMulator does. 0 differences is clean |
| `romreads` ×2 | out | The read fault's own measure. Any miss: the fault shows on this KIM with a good clock. 0 and 0: it didn't show in these runs, which doesn't say it can't |
| `busmargin` ×1 | out | The same read with the pointer over every low byte, and over RAM and ROM pages: which values miss. It was run on 2026-11-10 too |
| `ramwrites` ×1 | out | Whether bytes are stored wrong, as against misread, and whether the program's own code survives |

The counts are a record. The rate wanders from one power-up to the next, so they aren't compared with other days' counts,
and no cause is drawn from them: that work is on paper, in AC6502-ACE's `Bench/ALLIANCE-RAM.md`.

## What happened

In this order, in one sitting, with one power cycle to unplug the Keypad Card after `compare`. The Alliance is the 2039, this
KIM's own (the owner read its date code).

| Run | Result |
|---|---|
| `kimctl compare --freq 2` | 0 differences from KIMULATOR 1.6.0 |
| `romreads` ×2 | 0 and 0 misses in 2,048 passes each |
| `busmargin` ×1 | 0 in 256 passes |
| `ramwrites` ×1 | 0 wrong in 64 passes, the code sum intact |

By the reading above: the fault didn't show in these runs, which doesn't say it can't. The marked can wasn't run with the
Alliance in this session, so nothing here shows by an A/B that the can made the misses of 2026-11-10.
