"""The KIM Rev 1.1 build guide: the KIM Board Rev 1.1, and the KIM boards of the four-board build at Rev 1.1. Rev 1.1
needs no hand work, so the guide gives the parts that matter, the jumpers, the programmed parts, the meter check and
the first power-on. forge's build-notes/guides.py builds it into Docs/Build Guide/Rev 1.1/KIM Build Guide.pdf."""
from guide import *  # noqa: F401,F403
from _kim_common import boards_page, power_on_page

GUIDE = {
    'computer': 'KIM',
    'rev': '1.1',
    'boards': [('KIM', 'KIM Board', '1.1'), ('KIM', 'Keypad Card', '1.1'), ('KIM', 'Keypad Helper', '1.1'),
               ('KIM', 'Keypad LCD Helper', '1.1')],
    'svgs': {},
}

NONE_ = none('<b>Hand work: none.</b> Build each board from its Rev 1.1 parts list in <code>BOM.md</code>, set the jumpers on page 2, and program the parts listed there. Rev 1.1 has no power diode, and the Keypad Helper\'s parts list has its sockets.')
NOT_MADE = info("<b>No KIM Board Rev 1.1 has been made yet.</b> This guide comes from Rev 1.1's files, the KIM Board Rev 1.0, which is built and tested, and the other tested boards they copy. Each board's label, on page 2, says how far it is proven.")
PARTS = [
    ['U2, the RAM', 'Hitachi HM62256LP-70, from Jameco (82472)', 'The parts list orders it, and Rev 1.1\'s silkscreen names it. Don\'t substitute an Alliance AS6C62256: it has misread on the family\'s machines.'],
    ['U15, the ACIA', 'Rockwell R6551AP, from Jameco', 'Out of production. Leave JP2 and JP3 open for it. Close both only for a Rockwell R65C51P1 or R65C51P2, whose oscillator needs R24 and C27.'],
    ['U8, the PIA', 'W65C21N', 'As the parts list orders.'],
    ['X1', '1 MHz DIP-14 oscillator', 'The KIM\'s clock. A faster oscillator may not work in every build. With the Hitachi RAM, the KIM Board Rev 1.0 and the four-board build at Rev 1.0 both ran our tests clean at 2 MHz.'],
    ['U13, the LCD', '16×2 character LCD', 'On a socket and pin header, on four M2.5 × 10 female-female nylon standoffs with a nylon washer on each: the plate mounting drawing has the hardware.'],
    ['VR1', '10 kΩ trimmer', 'The LCD\'s contrast. R19 beside it is not fitted: it is only for a larger trimmer.'],
    ['The keys', '24 Cherry MX switches, clear keycaps', 'Print the legends from <code>CAD/Parts/Keycaps/KIM Keycaps.pdf</code> and fit one inside each cap.'],
    ['The breadboards', 'Two BusBoard BB830s', 'Snapped together and held down with double-sided tape, in the area the silkscreen draws.'],
]


def pages(G):
    p1 = f'''
<h1>KIM Rev 1.1: Build Guide</h1>
<p class="sub">How to build a KIM from Rev 1.1 boards: the KIM Board, the whole computer on one board, and the KIM boards of the older four-board build. Rev 1.1 makes on its PCBs the changes the Rev 1.0 guide makes by hand.</p>
{NONE_}
{NOT_MADE}
{render('KIM', 'KIM Board', '1.1', width='92%')}
<div class="cap" style="text-align:center"><b>The KIM Board Rev 1.1,</b> rendered from its PCB.</div>
{power_warning("The barrel jack, J7, goes straight to the power switch, SW27, so <code>VCC</code> gets the supply's full 5 V.")}
'''
    p3 = f'''
<h2>The parts that matter</h2>
{table(["Where", "Fit", "Why"], PARTS, ["86pt", "150pt", None])}
<p style="margin-top:4pt">The base plate, the screws, the standoffs and the feet are in <code>CAD/Drawings/KIM Single-Board Plate Mounting Drawing</code>. Both revisions of the KIM Board fit the same plate.</p>
<h2>Check the KIM Board with the meter, with no power on</h2>
<p>Use the continuity beep, with every chip in its socket.</p>
{table(["From", "To", "What this checks", "Expect"], [
    ["U1 pin 8 (VCC)", "U1 pin 21 (GND)", "VCC and GND not shorted", "<b>No steady beep.</b> A short chirp is the capacitors charging"],
    ["U1 pin 8 (VCC)", "SW27 pin 1", "The CPU has power through the switch", "Beep"],
], ["86pt", "92pt", None, "150pt"])}
<div class="warn" style="margin-top:6pt"><b>A steady beep from VCC to GND:</b> don't power the board. Look for a chip in its socket the wrong way round, a solder bridge, or a part in the wrong holes.</div>
'''
    return [p1, boards_page(G), p3, power_on_page(G)]
