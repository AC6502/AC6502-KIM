# Bench

The KIM's bench record: every bench session on the KIM, what it ran on, what it found, and where its logs are.

- **[LOG.md](LOG.md):** the running log, newest first, one entry per session, from 2026-11-03.
- **`logs/<date>-<label>/`:** each session's raw logs and summaries, as the tools wrote them.

What the KIM's 2 MHz sessions found, with the ACE's, is in AC6502-ACE's
[`Bench/2MHZ.md`](https://github.com/AC6502/AC6502-ACE/blob/main/Bench/2MHZ.md).

## What a log entry holds

The date; the machine and its boards, with their revisions; the parts that matter (chip, maker, date code or lot);
the jumpers and switches; the clock; the ROM; the program; the result; the log folder; and a one-line conclusion. A
session is logged in the repository of the machine it ran on, so every session on the KIM is here, whichever boards
it's built from. Each other repository whose board a session used has a one-line pointer back here.

The bench tools in forge's `bench/` write this log themselves: each run needs a session and its setup, saves its raw
text and summary in the session's `logs/<date>-<label>/`, and rewrites the session's entry at the top of `LOG.md`
([forge's `bench/README.md`](https://github.com/AC6502/AC6502-FORGE/blob/main/bench/README.md)). `Tests/kimctl.mjs`, which drives the KIM over serial and
compares it with the KIMULATOR, writes its own files: put them in the session's folder, and the entry by hand.

## The folders

| Folder | What it holds |
|---|---|
| `logs/2026-11-03-baseline/` | `kimctl`'s baseline against KIMULATOR 1.3.0 |
| `logs/2026-11-10-cart/` | The 1 MB Flash Cart's `step4d` run, the runner's raw log and console |
| `logs/2026-11-10-2mhz/` | Every `romreads` run at 2 MHz and the first `busmargin`, with the console in `console/` |
| `logs/2026-11-11-bios/` | `kimctl`'s baselines with BIOS 1.7 and the KC Monitor v1.1: with the ARMSID, and against KIMULATOR 1.4.0 |
| `logs/2026-12-15-kimboard/` | The first KIM Board at 1 MHz and 2 MHz: `kimctl`, `romreads` and `ramwrites` |
| `logs/2026-12-15-fourboard/` | The four-board KIM failing at 2 MHz, with the can later found bad, and the setups tried |
| `logs/2026-12-29-bios-1.9/` | BIOS 1.9 on the KIM Board: its test suite, and the false keys from `JOY()` |
| `logs/2027-01-01-fourboard-good-can/` | The four-board KIM clean at 2 MHz with the good can, and stopping with the bad one |
| `logs/2027-01-01-fourboard-alliance-2mhz/` | The same KIM with its Alliance and the good can: `kimctl`, `romreads`, `busmargin` and `ramwrites`, all clean |

Only plain text goes in git. The EEPROM reads, the ROM images and the builds are kept off the repository, on the
owner's Mac.
