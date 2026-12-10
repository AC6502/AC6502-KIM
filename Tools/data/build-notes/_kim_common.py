"""What both KIM build guides print: the boards, the jumpers, the programmed parts, the meter check and the first
power-on."""
from guide import *  # noqa: F401,F403

NEEDS = {
    ('KIM Board', '1.0'): 'Change 1, a wire link for D5. Fit the Hitachi RAM its parts list orders',
    ('KIM Board', '1.1'): 'Nothing by hand',
    ('Keypad Card', '1.0'): 'Nothing: fit the W65C21N its parts list orders, where the silkscreen says 65C21',
    ('Keypad Card', '1.1'): 'Nothing by hand',
    ('Keypad Helper', '1.0'): 'Change 2: U1 and U2 in sockets',
    ('Keypad Helper', '1.1'): 'Nothing by hand. Its parts list has the sockets',
    ('Keypad LCD Helper', '1.0'): 'Nothing: build it from its parts list',
    ('Keypad LCD Helper', '1.1'): 'Nothing by hand',
}


def boards_page(G):
    rev = G['rev']
    kim = [b for b in G['boards'] if b[1] == 'KIM Board']
    four = [b for b in G['boards'] if b[1] != 'KIM Board']
    other = ('A KIM Board Rev 1.1, or a Rev 1.1 helper, is in the KIM Rev 1.1 guide.' if rev == '1.0' else
             'A KIM Board Rev 1.0 is in the KIM Rev 1.0 guide: it takes a wire link this guide doesn\'t cover.')
    return f'''
{h2(None, "The boards in this build")}
<p>The KIM is built one of two ways, each with its own base plate; the two plates have the same holes. <b>The KIM Board</b> is the whole computer on one board, and the build this guide is for. <b>The four-board build</b> is the KIM as it was first made, from cards and helpers: the Keypad Card in a COB Backplane Helper, a VCS Main Board, the Keypad LCD Helper and the Keypad Helper, with two breadboards and the COB's Breadboard Helper. Its KIM boards are below; the Backplane Helper and the Breadboard Helper are in the COB's guides, and the Main Board in the VCS's.</p>
<h3>The KIM Board build</h3>
{boards_table(G, NEEDS, kim)}
<h3>The four-board build: its KIM boards</h3>
{boards_table(G, NEEDS, four)}
<p style="margin-top:4pt">{other} {LABEL_NOTE}</p>
{h2(None, "Jumpers and switches to set before the first power-on")}
{jumper_table(G['boards'])}
<p style="margin-top:4pt"><b>SW25, IO ENABLE</b>, on the KIM Board: switch 5 on, the serial port's window. The others pass a window's select to the breadboard headers, and matter only to a breadboard circuit that uses one.</p>
'''


def power_on_page(G):
    return f'''
{h2(None, "The programmed parts")}
{table(["Part", "Program it with", "How"], [
    ["U3 on the KIM Board, AT28C256", "A BIOS from AC6502-BIOS: BIOS 1.x, from its <code>v1.x</code> branch, as the KIM is built today, or BIOS 2.x, which the KIM also runs", "An EEPROM programmer, such as a TL866, before the chip goes in its socket"],
    ["U9 on the KIM Board, AT28C64", "<code>Firmware/KC Monitor/KC Monitor.bin</code> in this repository", "The same programmer"],
    ["The Keypad Card's AT28C64", "The same <code>KC Monitor.bin</code>, for the four-board build", "The same programmer"],
], ["110pt", "170pt", None])}
{h2(None, "First power-on")}
{boxes("J1, KIM ENABLE, on pins 1 and 2 (<code>KIM</code>), and J3 on pins 2 and 3 (page 2).", "VR1, the LCD's contrast trimmer, at its middle.", "A centre-positive 5 V supply in J7. Switch on with SW27.")}
<p>The LCD shows the KC Monitor's start screen, and a terminal on the serial port, if one is connected, shows the same:</p>
<pre>KIM MONITOR v1.1
--ESC TO START--</pre>
{boxes("No text, or a row of solid blocks: turn VR1 until the text is clear.", "Press the keypad's <b>ESC</b> key. The LCD shows the address and the byte there, and the terminal its <code>&gt; </code> prompt.", "A key moves the display: the keypad works.", "The reset button, SW26, brings back the start screen.")}
<h3>The serial port</h3>
<p>The KIM's DB-9, J2, is wired as DCE, so a straight-through cable reaches a PC. The KC Monitor's serial monitor runs at 19200 baud and speaks Wozmon's commands. Press ESC on the keypad, or send ESC from the terminal: either starts both.</p>
<h3>BASIC</h3>
<p>Switch off, move J1 to pins 2 and 3 (<code>BASIC</code>) and switch on: the BIOS starts on the serial port, and the keypad and the LCD do nothing. Always set J1 to BASIC before fitting a cartridge in the card slot, J4.</p>
'''
