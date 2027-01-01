# Bench log

Every bench session on the KIM, newest first, one entry per session. Each entry gives the machine and its boards,
the parts that matter with their date codes or lots, the jumpers and switches, the clock, the ROM, the program, the
result, the session's log folder, and a one-line conclusion. A session that used a board from another AC6502
repository says so, and that repository's `Bench/LOG.md` has a pointer back here. How the folders are laid out is in
[README.md](README.md).

**The machine these entries name, "today's KIM":** the VCS Main Board Rev 1.0 (6502-VCS), which carries the CPU, the
RAM, the ROM and the clock; the Backplane Helper Rev 1.0 and the Serial Card Rev 1.0 (both 6502-COB); and the Keypad
Card Rev 1.0, with the Keypad Helper Rev 1.0 and the Keypad LCD Helper Rev 1.0. The KIM Board Rev 1.0, which replaces
them all, was first built on 2026-12-15, and its entries name it. A COB Sound Card Rev 1.0 holding an ARMSID, and a
COB Storage Card Rev 1.0, go in today's KIM's slot when an entry says so.

**The parts these entries name:**
- **The RAM** on the Main Board: an Alliance AS6C62256-55PCN, date code 2039, lot CT45002B05W1G ("the 2039"),
  socketed. Also tried there: the ACE's Alliance, date code 2303 ("the 2303"), and a Hitachi HM62256LP-70 ("the
  Hitachi").
- **The RAM's `RB` and `WB` gate:** U5 on the Main Board, a surface-mounted 74HC00, lot not known.
- **The ROMs:** the Main Board's AT28C256 (the BIOS), and the Keypad Card's ROM (the KC Monitor), an AT28C64 or a
  One ROM standing in for it.

---

## 2027-01-01 · The four-board KIM at 2 MHz with the Alliance and the good can
<!-- bench session: logs/2027-01-01-fourboard-alliance-2mhz/ -->

- **Machine:** KIM: the Main Board Rev 1.0 (AC6502-VCS), the CPU, the RAM, the ROM and the clock; the Backplane Helper Rev 1.0 (AC6502-COB), on the Main Board's ribbon, whose breadboard end is plugged in too; the Serial Card Rev 1.0 (AC6502-COB), on the Backplane Helper; the Keypad Card Rev 1.0, with a W65C21S; unplugged for the forge programs; the Keypad Helper Rev 1.0; the Keypad LCD Helper Rev 1.0
- **Parts:** The Main Board's RAM: the Alliance AS6C62256, date code 2039. The Keypad Card's PIA: a W65C21S
- **Supply:** a USB-C supply, not measured
- **Jumpers and switches:** the defaults (owner)
- **Clock:** 2 MHz, the unmarked (good) can, MCO-1510A TQG 9H
- **ROM:** BIOS 1.9 (SHA-256 0c33cdbf…); KC Monitor v1.1 on the Keypad Card
- **Program:** `kimctl compare` with the Keypad Card in; `romreads`, `busmargin` and `ramwrites` with it unplugged
- **Result**, run by run in order:
  - `kimctl compare --freq 2` against KIMULATOR 1.6.0: 0 differences
  - `romreads` ×2: 0 failures (2mhz-alliance-run1), 0 failures (2mhz-alliance-run2)
  - `busmargin` ×1: 0 failures (2mhz-alliance-run1)
  - `ramwrites` ×1: 0 failures (2mhz-alliance-run1)
- **Log:** [`logs/2027-01-01-fourboard-alliance-2mhz/`](logs/2027-01-01-fourboard-alliance-2mhz/), with how the results were to be read, written before the
  runs, in `NOTES.md`
- **Conclusion:** with the good can, the four-board KIM runs clean at 2 MHz with its Alliance, the 2039: no misread in two `romreads` and one `busmargin`, and nothing stored wrong. On 2026-11-10 the same chip missed in all 8 of its `romreads` runs here, 2 to 54 a run, with the can since found bad. That points at the can for the KIM's misses, but doesn't show it: the bad can wasn't run with the Alliance again, the BIOS was 1.6 then, and the rate is known to wander. It doesn't clear the Alliance, which misread at 1 MHz on the ACE, the COB and the VCS with other clocks.

## 2027-01-01 · The four-board KIM at 2 MHz with the good can
<!-- bench session: logs/2027-01-01-fourboard-good-can/ -->

- **Machine:** KIM: the Main Board Rev 1.0 (AC6502-VCS), the CPU, the RAM, the ROM and the clock; the Backplane Helper Rev 1.0 (AC6502-COB), on the Main Board's ribbon, whose breadboard end is plugged in too; the Serial Card Rev 1.0 (AC6502-COB), on the Backplane Helper; the Keypad Card Rev 1.0, with a W65C21S; unplugged for ramwrites; the Keypad Helper Rev 1.0; the Keypad LCD Helper Rev 1.0
- **Parts:** The Main Board's RAM: a Hitachi HM62256LP-70 for the 2 MHz runs, then an Alliance AS6C62256 (date code not read), which stays in it. The Keypad Card's PIA: a W65C21S
- **Supply:** a USB-C supply, not measured
- **Jumpers and switches:** the defaults (owner)
- **Clock:** two 2 MHz cans, both MCO-1510A TQG 9H: the unmarked one (good) and the marked one (bad); each run's label names its can; then the 1 MHz can, which stays in it
- **ROM:** BIOS 1.9 (SHA-256 0c33cdbf…); KC Monitor v1.1 on the Keypad Card
- **Program:** `ramwrites` with the Keypad Card unplugged; `kimctl compare` with it in
- **Result**, run by run in order:
  - `ramwrites` ×2: 0 failures (2mhz unmarked can run1), error: nothing from the machine for 3 minutes (2mhz marked can run1)
  - The unmarked can again, the Keypad Card in: `kimctl compare --freq 2` against KIMULATOR 1.6.0: 0 differences.
    KillTheBit's and Dice's code, which changed on 2026-12-15, is unchanged.
  - Last, as the machine is kept, at 1 MHz with the Alliance: `kimctl compare`: 0 differences.
  - Not run: `romreads`, which read clean twice here on 2026-12-15 even with the bad can (owner).
- **Log:** [`logs/2027-01-01-fourboard-good-can/`](logs/2027-01-01-fourboard-good-can/), with the rules written before the runs in
  `NOTES.md`
- **Conclusion:** the bad 2 MHz can was the whole cause of the failures of 2026-12-15. In the setup that failed, the four-board KIM runs clean at 2 MHz with the good can, `ramwrites` stops with the bad one, and `kimctl compare` is clean with the good one back. Only the can changed between the two `ramwrites` runs. What is wrong with the can wasn't measured. The four-board KIM is cleared for 2 MHz with the Hitachi. Closes issues #4 and #3.

## 2027-01-01 · The first KIM Board's fit checks

- **Machine:** KIM: the KIM Board Rev 1.0, the first one built, with its top and its two breadboards fitted.
- **Program:** none: the owner's checks on the finished build, reported on this date.
- **Result:**
  - The board's support: no standoffs under the breadboards, and no flex that matters.
  - The top lines up, and is installed.
  - The breadboards clear with no issues. Rev 1.1's silkscreen outline for them is accurate.
- **Not run:** the LED latch at `$9400` on this board (owner). The circuit is already built on the four-board KIM, and
  no difference is expected.
- **Log:** none.
- **Conclusion:** the KIM Board Rev 1.0 fits its top and its breadboards, and needs no support under them. That ends
  its bring-up.

## 2026-12-29 · Today's KIM's EEPROM to BIOS 1.9 before its release

- **Machine:** no machine: the AT28C256 of today's KIM, the four-board one, in the TL866II+.
- **Program:** `minipro`: read twice first, then written, verified, and read back twice.
- **Result:** BIOS 1.8 (SHA-256 `0343d53e…`) → BIOS 1.9 before its release, SHA-256 `0c33cdbf…`, every
  read-back matching. It is the image in the entry below.
- **Log:** none; the reads are binary and stay on the bench machine.
- **Conclusion:** the chip is ready for today's KIM. It hasn't been started in it yet, and the KC Monitor hasn't been
  tried with 1.9 on either KIM.

## 2026-12-29 · BIOS 1.9 before its release, on the KIM Board, and the false keys from JOY()
<!-- bench session: logs/2026-12-29-bios-1.9/ -->

- **Machine:** KIM: the KIM Board Rev 1.0, the first one built; a GPIO Card Rev 1.0 (AC6502-COB) in the card slot, at
  `$9400` (IO 6); a GPIO Helper Rev 1.0 (AC6502-COB) on its PORT A, with its cable, for all but the first count
- **Parts:** not read off the board: as on 2026-12-15
- **Supply:** not measured
- **Jumpers and switches:** J1 at BASIC; J3 on ground
- **Clock:** 1 MHz
- **ROM:** BIOS 1.8; then BIOS 1.9 before its release, SHA-256 `0c33cdbf…`, written to the same chip, U3, and read back
  twice (moved to the programmer and back, 2026-12-29)
- **Program:** AC6502-BIOS `tests/hardware-joy.mjs`, and `tests/hardware.mjs` with the 1.x suite
- **Result:**
  - False keys, 1,000 reads a line, two lines a port:

    | | `JOY(1)` | `JOY(2)` |
    |---|---|---|
    | 1.8, the GPIO Card alone | 0, 0 | 0, 0 |
    | 1.8, the GPIO Helper on PORT A | 1,000, 1,000 | 1,000, 1,000 |
    | 1.9, the same | 0, 0 | 0, 0 |

    With the helper on, CA1 was flagged every time CA2 fell, 12 of 12, and never when it rose; without it, never. CB1,
    with nothing on PORT B, never was.
  - 1.9 after a power-on, before anything was typed: the program empty, `VARTAB` `$0802` (`first-1.9.txt`).
  - The suite on 1.9: 77 cases passed and both self-checks failed as they must (`suite-1mhz.jsonl`). Two of the 77
    failed at first: the runner sent Ctrl+C within a few ms of `RUN`, before the first line had started, so `CONT` had
    nothing to resume. They passed once it waited 0.1 s. 36 were skipped: the Monitor's own, and those that need a
    storage, clock or RAM card.
- **Log:** [`logs/2026-12-29-bios-1.9/`](logs/2026-12-29-bios-1.9/)
- **Conclusion:** BIOS 1.9 passes the BASIC suite on the KIM Board, and stops the false keys JOY() made with no keyboard encoder ([AC6502-BIOS #6](https://github.com/AC6502/AC6502-BIOS/issues/6)): 4,000 in 4,000 reads on 1.8, 0 on 1.9, with only the BIOS changed.

## 2026-12-15 · Today's KIM on BIOS 1.8, and at 2 MHz with the Hitachi
<!-- bench session: logs/2026-12-15-fourboard/ -->

- **Machine:** KIM: the Main Board Rev 1.0 (AC6502-VCS), the CPU, the RAM, the ROM and the clock; the Backplane Helper Rev 1.0 (AC6502-COB); the Serial Card Rev 1.0 (AC6502-COB); the Keypad Card Rev 1.0, with a W65C21S from stock; unplugged for romreads and ramwrites; the Keypad Helper Rev 1.0; the Keypad LCD Helper Rev 1.0
- **Parts:** The Main Board's RAM: the Alliance (the 2039) for the 1 MHz compare, then a Hitachi HM62256LP-70, moved 2026-12-15. The Keypad Card's PIA: a W65C21S, its W65C21N having gone to the KIM Board
- **Supply:** a USB supply, then a USB-C power bank with another cable, then the original USB-C supply (`NOTES.md`); not measured
- **Jumpers and switches:** the defaults, not checked this session
- **Clock:** 1 MHz for the first compare, then a 2 MHz oscillator
- **ROM:** BIOS 1.8; KC Monitor v1.1 on the Keypad Card
- **Program:** `kimctl` (`compare`, `programs`, `read`) with the Keypad Card in; `romreads` and `ramwrites` with it unplugged
- **Result**, run by run in order:
  - `kimctl compare` at 1 MHz with the Alliance: 0 differences. At 2 MHz with the Hitachi, `compare --freq 2`: Dice
    and KillTheBit change a byte of their own code, every run (`NOTES.md`).
  - `romreads` ×2: 0 failures (2mhz-run1), 0 failures (2mhz-run2)
  - `ramwrites` ×15: error: nothing from the machine for 3 minutes (2mhz-run1), error: nothing from the machine for 3 minutes (2mhz-run2), error: nothing from the machine for 3 minutes (2mhz-powerbank-run1), error: timed out after 10000 ms waiting for (buf) => buf.includes(NAK); had "" (2mhz-powerbank-run2), error: nothing from the machine for 3 minutes (2mhz-powerbank-run2b), 0 failures (2mhz-mainboard-only-run1), 0 failures (2mhz-mainboard-only-run2), error: nothing from the machine for 3 minutes (2mhz-helper-no-breadboard-run1), error: nothing from the machine for 3 minutes (2mhz-helper-no-breadboard-run2), 0 failures (2mhz-sc-on-main-helper-empty-run1), 0 failures (2mhz-sc-on-main-helper-empty-run2), error: nothing from the machine for 3 minutes (2mhz-sc-on-helper-again-run1), error: nothing from the machine for 3 minutes (2mhz-sc-on-helper-again-run2), error: nothing from the machine for 3 minutes (2mhz-breadboard-10uF-run1), error: nothing from the machine for 3 minutes (2mhz-breadboard-10uF-run2)
- **Log:** [`logs/2026-12-15-fourboard/`](logs/2026-12-15-fourboard/), with the setups behind each `ramwrites` label in
  `NOTES.md`
- **Conclusion:** at 1 MHz today's KIM matches the KIMULATOR on BIOS 1.8. At 2 MHz with the Hitachi it isn't
  clear: ROM reads are clean, but programs change their own code, and `ramwrites` stops whenever the Serial Card sits
  on the Backplane Helper, at the far end of the ribbon (stop, pass, stop over six runs), and completes with the
  Serial Card in the Main Board's own slot. The supply and a 10 µF at the breadboard are cleared. Issue #4 holds the
  next steps; the W65C21S on the Keypad Card is untested in a KIM, and its A/B waits for a second W65C21N.
  **Traced on 2027-01-01 to the 2 MHz can,** which was bad: see that day's entry. The W65C21S ran clean then.

## 2026-12-15 · The first KIM Board, at 1 MHz and 2 MHz
<!-- bench session: logs/2026-12-15-kimboard/ -->

- **Machine:** KIM: the KIM Board Rev 1.0, the first one built, with D5 a wire link
- **Parts:** U2 the Hitachi HM62256LP-70; U8 the W65C21N from today's KIM's Keypad Card; U3 AT28C256 with BIOS 1.8 and U9 AT28C64B with KC Monitor v1.1, both programmed 2026-12-15
- **Supply:** the ACE's brick, about 5.12 V (not measured this session)
- **Jumpers and switches:** J3 CTS EN on ground (pins 2-3; found on pins 1-2 at first); SW25 all eight on; no card, nothing on J5 or the breadboards. J1 at KIM for kimctl, at BASIC for the forge programs
- **Clock:** X1 1 MHz, then a 2 MHz oscillator
- **ROM:** BIOS 1.8; KC Monitor v1.1
- **Program:** `kimctl` (`info`, `compare` against KIMULATOR 1.5.1, `programs`) with J1 at KIM; `romreads` and
  `ramwrites` with J1 at BASIC; the keypad, the display, ESC and reset by hand.
- **Result**, run by run in order:
  - At 1 MHz: `kimctl info`: the vectors, `HW_PRESENT` `$10` and both ROMs as their files. `kimctl compare`: 0
    differences.
  - At 2 MHz: `kimctl compare` with the KIMULATOR at 1 MHz: 4 differences, all the clocks not matching (`NOTES.md`);
    `kimctl programs` ×2, the same; `kimctl compare --freq 2`: 0 differences.
  - `romreads` ×2: 0 failures (2mhz-run1), 0 failures (2mhz-run2)
  - `ramwrites` ×1: 0 failures (2mhz-run1)
  - Back at 1 MHz: the keypad, the display, ESC and reset work as on today's KIM.
- **Log:** [`logs/2026-12-15-kimboard/`](logs/2026-12-15-kimboard/), with the notes made at the bench in `NOTES.md`
- **Conclusion:** the first KIM Board works at 1 MHz and at 2 MHz with the Hitachi. Serial was silent until J3 went
  from pins 1–2 (the cable's `CTS`) to pins 2–3 (ground), as the build guide says; Rev 1.0's silkscreen doesn't name
  J3's pins. The `RESB` scope capture was dropped (owner, 2026-12-15). The flex, the top, the breadboards' clearance
  and the LED latch are still to be checked.

## 2026-12-15 · The KIM Board's ROMs

- **Machine:** no machine: the KIM Board Rev 1.0's two EEPROMs, before fitting, each in turn in the TL866II+.
- **Program:** `minipro`: each chip written, verified, and read back three times.
- **Result:** U3, an AT28C256 (`-p AT28C256`): BIOS 1.8, from AC6502-BIOS's `v1.x` branch (the same image as the
  `v1.8` tag), SHA-256 `0343d53e…`. U9, an AT28C64B (`-p AT28C64B`): KC Monitor v1.1,
  `Firmware/KC Monitor/KC Monitor.bin`, SHA-256 `4defbbea…`. Every read-back matched its image.
- **Log:** none; the reads are binary and stay on the bench machine.
- **Conclusion:** both ROMs are ready for the first KIM Board build.

## 2026-11-23 · The EEPROM to BIOS 1.8

- **Machine:** no machine: the Main Board's AT28C256, out of the KIM, in the TL866II+.
- **Program:** `minipro`: written, verified, and read back to the image twice.
- **Result:** BIOS 1.7 → 1.8, SHA-256 `0343d53e…`, every read-back matching.
- **Log:** none; the reads are binary and stay on the bench machine.
- **Conclusion:** the KIM runs BIOS 1.8 from here on. A `kimctl compare` against KIMULATOR 1.5.0, for a new baseline,
  is still to be run.

## 2026-11-15 · The Clock Card Rev 1.0

- **Machine:** today's KIM, with the Clock Card in the Main Board's card slot.
- **Other boards:** the Clock Card Rev 1.0 (6502-COB).
- **Parts:** the Main Board's 1 MHz oscillator moved to the Clock Card.
- **Supply:** the Clock Card's barrel jack.
- **Clock:** 1 MHz, from the Clock Card.
- **ROM:** BIOS 1.7, KC Monitor v1.1.
- **Program:** by hand.
- **Result:** the KIM ran on the card's clock and power, and the card's reset button reset it.
- **Log:** none kept.
- **Conclusion:** the Clock Card Rev 1.0 works: recorded as Tested in 6502-COB.

## 2026-11-11 · BIOS 1.7 and the KC Monitor v1.1

- **Machine:** today's KIM; the Sound Card (ARMSID) in its slot or not, as the results say, and for the CF probe a
  Storage Card.
- **Other boards:** the Sound Card Rev 1.0 and the Storage Card Rev 1.0 (both 6502-COB).
- **Parts:** the 2039 in the Main Board's RAM socket. CF cards: a Promaster 128 MB and two SanDisk Ultra II 2 GB.
- **Clock:** 1 MHz.
- **ROM:** bench builds of BIOS 1.x (`c7f6f6b4…` for the SID probe, `729b6ace…` for the CF probe), then the released
  BIOS 1.7 (`49be5865…`); the KC Monitor v1.1 (`4defbbea…`) in the One ROM.
- **Program:** `kimctl` (`Tests/kimctl.mjs`): `read` at the KC Monitor after each boot, with the bytes set to `$FF`
  first; `info` and `compare` against the KIMULATOR.
- **Result:**
  - The SID probe: slot empty, `HW_PRESENT` `$10` on 10 of 10 boots (BIOS 1.6 read `$50`); the ARMSID Sound Card,
    `$50` on 10 of 10.
  - The CF probe, time to ready: the Promaster 425.6–425.9 ms, the SanDisks up to 545.1 ms; no card or an empty
    socket, the full 50,000 polls; a busy card answered `$80` on every boot.
  - The KC Monitor v1.1: the program's first character is no longer lost (Hello, KIM says `0800: ADHELLO, KIM`).
  - In its standard setup (the Serial Card only; BIOS 1.7, KC Monitor v1.1) against KIMULATOR 1.4.0: both ROMs match
    their files, all 15 series programs behave alike, the empty windows read alike, 0 differences.
  - The TL866II+ dropped I/O5 on reads until the EEPROM was reseated; three reads then matched exactly.
- **Log:** [`logs/2026-11-11-bios/`](logs/2026-11-11-bios/): `kim-baseline-2026-11-11.json` (with the ARMSID) and
  `kim-baseline-2026-11-11-kimulator-1.4.0.json`, the baseline the KIM Board's bring-up is compared with
- **Conclusion:** BIOS 1.7 and the KC Monitor v1.1 pass on the KIM; the KIM's ROMs hold them, and move to the KIM Board
  when it's built.

## 2026-11-10 · The read fault at 2 MHz

- **Machine:** today's KIM with no cart and the 2 MHz oscillator. The same serial cable went between it and the ACE
  (6502-ACE's log for the day).
- **Parts:** the RAM in turn: the 2039; the 2303; the Hitachi; the 2039 again.
- **Clock:** 2 MHz.
- **ROM:** BIOS 1.6, KC Monitor v1.0.
- **Program:** `romreads` (2,048 passes a run), and `busmargin` once (with BIOS 1.6's image, so ROM pages decode).
- **Result:**

  | UTC | RAM | `romreads` |
  |---|---|---|
  | 16:18–16:38 | the 2039, cold to warm | 34, 53, 42, 54 |
  | 19:12 | the 2039 | 16, 8 |
  | 19:41 | the 2303 | 10, 0 |
  | 19:55 | the Hitachi | 0, 0 |
  | 20:09 | the 2039 again | 2, 6 |

  With the 2039 every bad read was the pointer `$F3` (or `$F1`) read with D2 set; with the 2303, `$E5` with D4 set.
  `busmargin`, its first run on hardware: 2 in about 67 million reads.
- **Log:** [`logs/2026-11-10-2mhz/`](logs/2026-11-10-2mhz/), with each run's console output in `console/`
- **Conclusion:** the KIM has the ACE's read fault at 2 MHz, on another bit, with either Alliance chip, and not with
  the Hitachi. The KIM isn't cleared for 2 MHz: its `RB`/`WB` gate is surface-mounted, so no other gate was tried.
  6502-ACE's `Bench/2MHZ.md` has the rest.
  **These runs used the 2 MHz can since found bad.** With a good one, on 2027-01-01, the 2039 read 0 and 0.

## 2026-11-10 · The 1 MB Flash Cart in the KIM

- **Machine:** today's KIM with only the CPU, the RAM, the ROM and the Serial Card on the bus: the Keypad Card and the
  breadboard disabled. The 1 MB Flash Cart in the Main Board's slot, with `CartReads-1M.crt`.
- **Other boards:** the Flash Cart Rev 1.0, 1 MB build (6502-VCS).
- **Parts:** the 2039.
- **Clock:** 1 MHz.
- **ROM:** BIOS 1.6, with the cart's loader.
- **Program:** `step4d` through `daemon.mjs`.
- **Result:** 0 in every condition, about a million reads each. The same cart had failed hundreds to thousands of
  times a run in the ACE that evening.
- **Log:** [`logs/2026-11-10-cart/`](logs/2026-11-10-cart/)
- **Conclusion:** the 1 MB cart reads cleanly in the KIM. On 2026-11-21 the ACE's misreads were traced to its RAM, not
  the cart.

## 2026-11-03 · A baseline against KIMULATOR 1.3.0

- **Machine:** today's KIM, with the Sound Card (an ARMSID) in the slot for part of the session.
- **Other boards:** the Sound Card Rev 1.0 (6502-COB).
- **Clock:** 1 MHz.
- **ROM:** BIOS 1.6, KC Monitor v1.0.
- **Program:** `kimctl`: `read`, `info`, and `compare` against KIMULATOR 1.3.0.
- **Result:**
  - Empty I/O windows read their own high address byte: `$981B` and `$9800` both `$98`, ten times running.
  - `HW_PRESENT` read `$50` with or without the Sound Card; with it empty it should read `$10`: the SID probe finds a
    SID in an empty slot.
  - Both ROMs match their files, and all 15 series programs load, run and come back alike, but for two differences:
    the SID probe's, and the KC Monitor losing the first character a program prints.
- **Log:** [`logs/2026-11-03-baseline/`](logs/2026-11-03-baseline/)
- **Conclusion:** two BIOS faults to fix, both fixed in BIOS 1.7 and the KC Monitor v1.1 (2026-11-11).
