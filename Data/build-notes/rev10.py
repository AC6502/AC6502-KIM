"""The KIM Rev 1.0 build guide: the KIM Board Rev 1.0, and the KIM boards of the four-board build at Rev 1.0.
forge's build-notes/guides.py builds it into Docs/Build Guide/Rev 1.0/KIM Build Guide.pdf. The text follows BOM.md's build
notes; the figures are drawn from the boards' PCB files."""
from guide import *  # noqa: F401,F403
from figs import marked
from _kim_common import boards_page, power_on_page

GUIDE = {
    'computer': 'KIM',
    'rev': '1.0',
    'boards': [('KIM', 'KIM Board', '1.0'), ('KIM', 'Keypad Card', '1.0'), ('KIM', 'Keypad Helper', '1.0'),
               ('KIM', 'Keypad LCD Helper', '1.0')],
    'svgs': {'kim': ('KIM', 'KIM Board', '1.0'), 'keypad': ('KIM', 'Keypad Helper', '1.0')},
}

BUILT = info("<b>The KIM Board Rev 1.0 is built and tested.</b> If serial stays silent on yours, look at J3 first: its shunt goes on pins 2 and 3, the pair away from the square pad. The silkscreen doesn't name the pins.")
PARTS = [
    ['U2, the RAM', 'Hitachi HM62256LP-70, from Jameco (82472)', 'The parts list orders it; the silkscreen says AS6C62256. The Alliance AS6C62256 has misread on the family\'s machines, now and then returning a byte with one bit wrong.'],
    ['U15, the ACIA', 'Rockwell R6551AP, from Jameco', 'Out of production. Rev 1.0 has no pads for the crystal jumpers Rev 1.1 adds, so a Rockwell R65C51P or a W65C51 can\'t run here.'],
    ['U8, the PIA', 'W65C21N', 'As the parts list orders.'],
    ['X1', '1 MHz DIP-14 oscillator', 'The KIM\'s clock. A faster oscillator may not work in every build. With the Hitachi RAM, the KIM Board Rev 1.0 and the four-board build at Rev 1.0 both ran our tests clean at 2 MHz.'],
    ['U13, the LCD', '16×2 character LCD', 'On a socket and pin header, on four M2.5 × 10 female-female nylon standoffs with a nylon washer on each: the plate mounting drawing has the hardware.'],
    ['VR1', '10 kΩ trimmer', 'The LCD\'s contrast. R19 beside it is not fitted: it is only for a larger trimmer.'],
    ['The keys', '24 Cherry MX switches, clear keycaps', 'Print the legends from <code>CAD/Parts/Keycaps/KIM Keycaps.pdf</code> and fit one inside each cap.'],
]


def pages(G):
    p1 = f'''
<h1>KIM Rev 1.0: Build Guide</h1>
<p class="sub">How to build a KIM from Rev 1.0 boards: the KIM Board, the whole computer on one board, and the KIM boards of the older four-board build. Rev 1.0 needs two changes beyond its parts lists, below; Rev 1.1 makes them on the PCB.</p>
{changes_table([
    ("Fit a wire link in place of D5, not a 1N5819", "KIM Board 1.0", "Every board"),
    ("Fit U1 and U2 in sockets", "Keypad Helper 1.0", "The four-board build"),
])}
{BUILT}
{render('KIM', 'KIM Board', '1.0', width='92%')}
<div class="cap" style="text-align:center"><b>The KIM Board Rev 1.0,</b> rendered from its PCB.</div>
{power_warning("The barrel jack, J7, goes to the power switch, SW27, through change 1's link, so <code>VCC</code> gets the supply's full 5 V.")}
'''
    p3 = f'''
<h2>The parts that matter</h2>
{table(["Where", "Fit", "Why"], PARTS, ["86pt", "150pt", None])}
<p style="margin-top:4pt">The base plate, the screws, the standoffs and the feet are in <code>CAD/Drawings/KIM Single-Board Plate Mounting Drawing</code>.</p>
{h2(1, "KIM Board: a wire link in place of D5")}
<p>D5 is a 1N5819 between the barrel jack and the power switch in Rev 1.0's files. It dropped <code>VCC</code> to about 4.6 V, close to the 4.5 V floor of several parts, and Rev 1.1 has none. Fit a wire link from one of its pads to the other instead: a clipped resistor leg does. On a board already built with the diode, remove it and fit the link.</p>
<div class="side" style="grid-template-columns:3.2in 1fr">
<div>{fig(marked('kim', [{'ref': 'D5', 'label': 'D5: the link', 'at': 'below'}, {'pad': 'J7:1', 'label': 'J7 pin 1', 'color': BLUE_, 'at': 'right'}, {'pad': 'SW27:2', 'label': 'SW27 pin 2', 'color': BLUE_, 'at': 'left'}], margin=6, min_w=40), "<b>Figure 1.</b> D5's two pads, beside the barrel jack, J7, and the power switch, SW27.")}</div>
<div>{boxes("A wire link across D5's two pads, soldered on the underside.", "With the meter, power off: J7 pin 1, the jack's center, beeps to SW27 pin 2.")}</div>
</div>
{h2(2, "Keypad Helper: U1 and U2 in sockets")}
<p>For the four-board build. Rev 1.0's parts list fits U1 and U2 straight to the board. Fit them in sockets instead, as Rev 1.1 does: an 18-pin and a 14-pin, both 0.3 in, the ones in Rev 1.1's parts list. They fit Rev 1.0's holes; Rev 1.1 only adds their outline to the silkscreen. Fit the 5 mm pitch capacitors in Rev 1.0's parts list, and use Rev 1.0's own top, whose key windows are cut for its keys.</p>
{fig(marked('keypad', [{'ref': 'U1'}, {'ref': 'U2'}], margin=5), "<b>Figure 2.</b> U1 and U2 on the Keypad Helper Rev 1.0.", "width:4.2in")}
{boxes("U1 in an 18-pin socket, U2 in a 14-pin socket, notches as the silkscreen shows.")}
'''
    p4 = f'''
<h2>Check the KIM Board with the meter, with no power on</h2>
<p>Use the continuity beep, with every chip in its socket.</p>
{table(["From", "To", "What this checks", "Expect"], [
    ["J7 pin 1", "SW27 pin 2", "Change 1's link is on", "Beep"],
    ["U1 pin 8 (VCC)", "U1 pin 21 (GND)", "VCC and GND not shorted", "<b>No steady beep.</b> A short chirp is the capacitors charging"],
    ["U1 pin 8 (VCC)", "SW27 pin 1", "The CPU has power through the switch", "Beep"],
], ["86pt", "92pt", None, "150pt"])}
<div class="warn" style="margin-top:6pt"><b>A steady beep from VCC to GND:</b> don't power the board. Look for a chip in its socket the wrong way round, a solder bridge, or a part in the wrong holes.</div>
{power_on_page(G)}
'''
    return [p1, boards_page(G), p3, p4]


BLUE_ = '#1f5fbf'
