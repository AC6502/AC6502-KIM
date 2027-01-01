# Revisions

Every revision of every board in this repository, and what is known about each. The dates of the checks are at the end.

**Status** says what has happened to a revision:

- **Made, matches order:** JLCPCB's own copy of the order is byte-identical to the production zip here, and the PCB file regenerates the same copper, mask, outline and holes. This compares files with the order. It says nothing about whether the board works: that's the **Label**.
- **Made, not compared:** the board exists, but its files haven't been compared with an order.
- **Ordered:** placed, and not yet arrived.
- **Drawn:** the files are complete, and the board hasn't been ordered.
- **Never made**, or **To confirm** where nothing on record says either way.

**Label** says whether a builder can rely on a revision. Make the newest revision of a board, and check its label first:

- **Tested:** This revision was built and tested.
- **Proven design:** Not built at this revision, but its circuit is proven. Either it is a tested revision's circuit, or each change copies a circuit built and tested on another board or on the bench, or is a textbook circuit that leaves everything the tested revision does as it was. Any other change is silkscreen text, part values, mounting holes, outline clean-up, parts moved a fraction of a millimeter onto their grid, capacitor pitch, socket outlines, a footprint swap with the same holes, a solder jumper's default, the solder mask or paste at a card edge, or tracks rerouted or pours refilled with DRC and the netlist check passing. A builder can treat it as tested.
- **Untested:** The circuit, the power path or the layout changed in a way that only a built board proves, or the board has never been built at all.

**Holes** is how far the corner mounting holes sit from the board's edges. The standard is 6 mm, and 5 mm on the ACE Board, the ACE CF Adapter, the ACE SD Adapter and the Keyboard Helper. A dash means a card or cart, which has no corner holes.

| Board | Rev | Status | Label | Order | Ordered | Made from | Tindie stock | Size (mm) | Holes | Top panel | Enclosure | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KIM Board | 1.0 | Made, matches order | **Tested** | Y100 | 2026-11-02 | `5c88728` | 4 | 280×220 | 6 mm | yes | — |  |
| KIM Board | 1.1 | Drawn | **Proven design**: the same circuit as the tested Rev 1.0, with no diode in the power path, the ACIA's crystal jumpers (open as made) and silkscreen, each proven on other boards |  |  |  | — | 280×220 | 6 mm | yes | — |  |
| Keypad Card | 1.0 | Made, matches order | **Tested** | Y90 | 2026-05-10 | `5652134` | 3 | 100×57.62 | — | — | — |  |
| Keypad Card | 1.1 | Drawn | **Proven design**: silkscreen text and the bare card edge |  |  |  | — | 100×57.62 | — | — | — |  |
| Keypad Helper | 1.0 | Made, matches order | **Tested** | Y51 | 2024-07-07 | `AC6502-COB b8f89eb` | 4 | 100×150 | 6 mm | yes | — | copper drawn differently by today's KiCad, as recorded in audit.py |
| Keypad Helper | 1.1 | Drawn | **Proven design**: key names on the silkscreen, socket outlines, capacitor pitch, the keys on a true 19 mm grid |  |  |  | — | 100×150 | 6 mm | yes | — |  |
| Keypad LCD Helper | 1.0 | Made, matches order | **Tested** | Y54 | 2024-08-06 | `AC6502-COB 48c5bde` | 4 | 100.26×64.68 | 5.68–6.25 mm | yes | — |  |
| Keypad LCD Helper | 1.1 | Drawn | **Proven design**: silkscreen, outline clean-up |  |  |  | — | 100×65 | 6 mm | yes | — |  |

JLCPCB's orders were checked on 2026-11-04: each production zip marked *Made, matches order* was compared byte for byte with JLCPCB's copy, and its PCB regenerated to the same copper, mask, outline and holes. Each time this table is written, every PCB is checked again against its production zip, for copper and drill holes. Tindie stock is each revision's stock in its computer's Tindie listings, from `Data/tindie.json`; a dash is a revision not on sale.

<!-- History: hand-written. forge keeps everything from here to the end. -->

## History

What changed in each revision of each board, newest first. The table above has the facts about each one.

**Mounting holes, 2026-11-30.** Every mounting hole in the family is a `MountingHole` library footprint marked *not in schematic*, with a unique reference (`H1`, `H2`, ...), hidden, and no link to a schematic symbol; no schematic has a mounting hole (owner, 2026-11-30). Here: the Keypad LCD Helper 1.0, whose four `REF**` holes are now H1–H4, as Rev 1.1 numbers the same holes. Made and ordered revisions were cleaned up too: the change is only to the PCB file, and a plot of every copper, paste, silkscreen, mask, outline and drill layer before and after is the same image. Only the mask layers' Gerber X2 attributes, which tag each hole pad with its reference, would read the new names. The production zips stay as JLCPCB received them.

**The generated logos on the boards, 2026-11-14.** Every revision not yet made now prints its logo exactly as forge's `logos/generate.py` draws it. KiCad keeps a copy of each footprint in the PCB, so when the library's logos were redrawn from Bebas Neue the boards still carried the older traced copies. forge's `logos/embed.py` put the library's logo into each of the 4 revisions here (KIM Board 1.1, Keypad Card 1.1, Keypad Helper 1.1, Keypad LCD Helper 1.1), keeping the center of the print where it was, and its check in `derived-check.py` keeps them in step. The difference is under 0.02 mm on each, below what the silkscreen prints. forge's `revision-audit/gproof.py` shows only the front silkscreen changed on each. Made revisions keep the logo they were made with.

**Title blocks, 2026-11-14.** Every schematic's and PCB's title block names the family as it is: `AC6502 <Board>`, not `6502 <Board>`, on all 8 revisions, the made ones included. The Keypad LCD Helper's two projects pointed at a drawing sheet that exists nowhere (`Worksheets/6502.kicad_wks`); they now use KiCad's default sheet, as every other project does, and their PDFs look like the rest. The title block is drawing-sheet text, which no Gerber layer carries: every PCB plots exactly as before (forge's `revision-audit/gproof.py`), so no board and no label changed, and the made revisions' production zips are as JLCPCB received them. The schematic PDFs are regenerated. The production zip of each revision not yet made (4) is named from the title, so it is now `AC6502_<Board>_<Rev>.zip`, its contents unchanged. The board logos still read "6502". forge's `revision-audit/audit.py` checks the titles.

**Reference text size, 2026-11-14.** Every reference printed on the silkscreen of a revision not yet made is 1.0 mm high and wide, with a 0.15 mm stroke, as 970 of the family's 991 already were. forge's `revision-audit/audit.py` checks it. Every reference here already was.

**IC designators and values, 2026-11-13.** On every revision not yet made, each IC's designator sits centered at one short end of its footprint, the text running along that end, and a through-hole IC's value sits at the other end. Where the center is taken, the text is aligned to the end's left or right edge. A surface-mount IC's value is hidden, because a small package leaves no room for it, and a module whose outline names it keeps its silk as it is. A ZIF socket's texts sit on its silk outline, not its lever. forge's `revision-audit/audit.py` checks the values. Moved: KIM Board 1.1 and Keypad Card 1.1. The KIM Board's U8 and U10 keep their texts at their ends, under the LCD module. Silk only: no copper moved, and no label changed. The made revisions keep their silk as made.

**The board logo's place, 2026-11-13.** Every board logo on a revision not yet made sits in one place for its kind of board. A card's or cart's logo reads bottom to top on the left, 2.5 mm from the edge and centered on the body; any other board's runs along its edge on the line of that edge's corner holes, centered or with its end 11.5 mm from the corner (forge's `logos/standard.json`, checked by forge's `logos/placement.py`). Moved, each by at most 2.5 mm: KIM Board 1.1, Keypad Card 1.1, Keypad Helper 1.1 and Keypad LCD Helper 1.1. Silk only: no copper moved, DRC is unchanged, and no label changed. The made revisions keep their logos where they are.

**JLCPCB's order-number marker, 2026-11-13.** The `JLCJLCJLCJLC` text is gone from the silkscreen of every revision not yet made: Keypad Card 1.1, Keypad Helper 1.1 and Keypad LCD Helper 1.1 (the KIM Board 1.1 never had it). It told JLCPCB where to print its order number. JLCPCB stopped printing order numbers in May 2026, and its help page now asks for the text not to be there. Only the front silkscreen changed, so no label did. The made revisions keep the text, which JLCPCB ignores.

**Schematic drawing, 2026-11-06.** Every schematic's 6502 bus, cart and card connectors are drawn one way, made revisions included: a short wire and a global label on each used pin, a no-connect flag on each unused one, and GND and VCC as global labels. Bus lines, bus entries and local labels for the bus are gone. Each label's name matches the board's silk. Where pins 4 and 6 carry `EXP1` and `EXP0`, or a cartridge grounds them, a note on the schematic says what `HRDB` does with them (see the hardware README's [Extra pins](Hardware/README.md#extra-pins-exp0exp3-and-hrdb)). No netlist changed, so no board did: the schematic PDFs are regenerated, and a few PCB files carry the new net names, as text only.

### KIM Board

**Rev 1.1** (drawn, not yet made)

- The silkscreen says `SERIAL (DCE)` at J2, the family's name for a serial port with its role. Rev 1.0's says `DB9 FEMALE (DCE)`.
- The two breadboard outlines on the silkscreen are the breadboards' measured size, 165 × 54 mm each (two BusBoard BB830s, measured by the owner, who confirmed the outlines on 2027-01-01), centered on the same line between them as Rev 1.0's 165.1 × 57.15 outlines. The `BREADBOARDS` keep-out area, where no part may sit, is the same 165 × 108 block, so the bottom-left mounting hole is now clear of it.
- D5, Rev 1.0's 1N5819 between the barrel jack (J7) and the power switch (SW27), is gone (owner, 2026-11-16): the jack goes straight to the switch, on the track that ran through D5, so `VCC` gets the supply's full 5 V. The diode guarded against a reversed supply but dropped `VCC` to about 4.6 V, close to the 4.5 V floor of several parts. Use a center-positive 5 V supply.
- Nothing else changed: the rest of the copper, mask, holes and outline are Rev 1.0's.
- U5, the 74HC00 that makes the RAM's and ROM's `RB` and `WB` from `PHI2` and `RWB`, and U2's `/OE` (pin 22), on `RB`, are as on Rev 1.0. U2's value is `HM62256LP-70`, the Hitachi the parts list orders for both revisions, where Rev 1.0's silkscreen says `AS6C62256` (owner, 2026-11-28). Rev 1.1 was drawn with a 74HCT00 at U5 (2026-11-11) and with U2's `/OE` on the inverted `RWB`, the one-wire fix (2026-11-23), after an Alliance AS6C62256 misread on the ACE and on today's KIM. Both came out on 2026-11-28 (owner), when the RAM became the Hitachi, which hasn't misread in testing.
- Adds the ACIA's optional crystal parts, as on the COB Serial Card: `R24` (1M) across XTLI and XTLO through solder jumper `JP2`, and `C27` (22 pF) from XTLI to ground through `JP3`. Both jumpers ship open, for the R6551AP. Close both for a Rockwell R65C51P1 or R65C51P2, whose oscillator won't start on a bare crystal (an R65C51P2 ran clean this way on a Serial Card on 2026-11-11), or for a WDC W65C51.
- Rev 1.0's bring-up, finished on 2027-01-01, found no fault in the circuit, and the top and the breadboards fit, so it changed nothing here. From 2026-11-23 to 2026-11-28 Rev 1.1 was to be built in place of Rev 1.0, for the one-wire fix above; with that reversed, Rev 1.0 was built first after all (owner, 2026-11-28).
- The silkscreen and the schematic name U1 `W65C02S`, the WDC part the parts list orders, where Rev 1.0's say `65C02` (2026-12-02).

**Rev 1.0**

- Initial release, ordered on 2026-11-02 and made by JLCPCB. The first one was built and passed its tests on 2026-12-15. It is built with the Hitachi HM62256LP-70 at U2 that the parts list orders, and the build notes in `BOM.md` (owner, 2026-11-28). `Hardware/KIM Board/Rev 1.0/` and `Production/KIM Board/Rev 1.0/` match the boards JLCPCB made (order Y100). The Gerbers and drill files in the production zip are byte-for-byte what JLCPCB received.
- D5 is marked do-not-fit in Rev 1.0's files, with a note on the schematic to fit a wire link in its place (owner, 2026-11-16). The board as made has its pads; the 1N5819 there dropped `VCC` to about 4.6 V.

### Keypad Card

**Rev 1.1** (drawn, not yet made; Rev 1.0 is sold first)

- The silkscreen says `W65C21N` at U3, as on the KIM Board. Rev 1.0's says `65C21`. Nothing else changed on the board: the tracks, pads and holes are Rev 1.0's.
- The schematic uses the library's current `PIA 6521` symbol. Rev 1.0's schematic holds an older copy with different pin types, which ERC reports as a mismatch. The pins and their connections are the same.
- The card edge is bare: no solder mask on the tab, front or back, from where its fillets end, so the fingers seat better in the slot and make better contact. Rev 1.0 has mask between the fingers. The fingers carry no solder paste, so no stencil prints paste onto them. The outline is redrawn to the one card shape every card shares, placed by the fingers: it moved up to 0.05 mm from Rev 1.0's, and no track, pad or hole moved. The ground pours are refilled to suit.

**Rev 1.0**

- Initial release, and the board on sale. Built and tested. `Hardware/Keypad Card/Rev 1.0/` and `Production/Keypad Card/Rev 1.0/` match the boards JLCPCB made (order Y90). The Gerbers and drill files in the production zip are byte-for-byte what JLCPCB received.

### Keypad Helper

**Rev 1.1** (drawn, not yet made; Rev 1.0 is sold first)

- U1 (MM74C922) and U2 (74HC00) have socket outlines, as every logic chip in the family does, so a chip can be changed without desoldering it. Their pads and holes are Rev 1.0's: the outline is only silkscreen, and the same sockets fit a Rev 1.0. The parts list adds an 18-pin and a 14-pin socket.
- C1–C4 are 2.5 mm pitch disc capacitors, the family's standard part, where Rev 1.0 has 5 mm. Each keeps its pin 1 where Rev 1.0 has it.
- The 24 keys sit on one true 19 mm grid, as the KIM Board's keypad does. On Rev 1.0, SW6 sits 0.08 mm and SW18–SW20 and SW22–SW24 0.19 mm to the right of their columns. The top's key windows move with them. The tracks to those keys' columns, `X2`–`X4`, move 0.19 mm with them, and the track carrying the `C2` signal, with its via, 0.55 mm to the right, clear of C3's new pad.
- The silkscreen and schematic name each key as the KIM Board's keypad does: `ESC`, `INS`, `PGUP`, `A`, `UP`, `DEL`, `PGDN`, `B`, the digits, `C`–`F`, `LEFT` and `RIGHT`. Rev 1.0 numbers them 0–23. Each key is in the same place and on the same encoder row and column as its namesake on the KIM Board, so it sends the same code.

**Rev 1.0**

- Initial release, and the board on sale. Built and tested. `Hardware/Keypad Helper/Rev 1.0/` and `Production/Keypad Helper/Rev 1.0/` match the boards JLCPCB made (order Y51). The Gerbers and drill files in the production zip are byte-for-byte what JLCPCB received.
- The PCB file was restored to that layout on 2026-11-04. Later edits only changed pad shapes, when footprints were refreshed, so they don't make a Rev 1.1. The schematic and BOM are today's, and they match this copper.
- U1 and U2 use the footprints the board was made with, without the socket outline.

### Keypad LCD Helper

**Rev 1.1** (drawn, not yet made; Rev 1.0 is sold first)

- The silkscreen labels J3 `KEYPAD HELPER`. Rev 1.0's says `KEYBOARD HELPER`.
- The outline is a clean 100 × 65 mm, centered on the mounting holes, which are 6 mm from each edge. Rev 1.0's outline is hand drawn, slightly skewed and 100.26 × 64.69 mm. The holes don't move, so both revisions fit the same plate and top panel.

**Rev 1.0**

- Initial release, and the board on sale. `Hardware/Keypad LCD Helper/Rev 1.0/` and `Production/Keypad LCD Helper/Rev 1.0/` match the boards JLCPCB made (order Y54). The Gerbers and drill files in the production zip are byte-for-byte what JLCPCB received.
