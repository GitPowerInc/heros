"""AI: The room with the painting: a framed portrait on a stone wall, drawn frame by frame.

Same idea as ASCII/ascii_gameover.py - print a frame, send the cursor back up with "\\033[11A",
print the next one over it. Nothing much happens, on purpose: you are supposed to stand there
and look at it.

  - the room is built once: ceiling, wall, floor, a rug in front of the picture;
  - the picture is framed and hangs on the wall, a crude portrait, all yours to admire;
  - the eyes blink every fifth frame, and only for one frame - it is watching you;
  - dust drifts along the two strips of wall either side of the frame, and wraps round;
  - two torches on the wall flicker: the flame changes shape frame by frame;
  - colour when the terminal takes it, plain ASCII otherwise (never a crash, never a blank page).

    from ASCII.ascii_painting import ascii_painting
    ascii_painting()
"""

import os
import sys
import time

width:int = 50
height:int = 11
paintingAt:int = 13               # the column where the frame starts
paintingWidth:int = 24
paintingTop:int = 2               # the row where the frame starts
frames:int = 10
blinkEvery:int = 5                # the portrait blinks every fifth frame
faceLines:list = [                # the picture itself, the frame goes around it
    ".------------.",
    "/   %%%%%%%%  \\",
    "|  o        o  |",
    "|      ^       |",
    "\\    \\___/    /",
]
torchGlyphs:list = ["*", ",", "'", "*", ",", "'", "*", ",", "'", "*"]
torches:list = [[8, 3], [41, 3]]   # column, row of the flame
moteGlyphs:list = [".", "'", ".", ","]
rugGlyph:str = "="           # the rug, one flat band of colour
paints:dict = {
    ":": "\033[38;5;244m", ";": "\033[38;5;240m",     # the stone wall
    "_": "\033[38;5;240m",                            # ceiling and floor
    "+": "\033[38;5;137m", "-": "\033[38;5;137m",     # the gilded frame
    "|": "\033[38;5;137m",
    "%": "\033[38;5;180m",                            # the hair in the picture
    "o": "\033[38;5;252m", "^": "\033[38;5;252m",     # the face in the picture
    "\\": "\033[38;5;252m", "/": "\033[38;5;252m",
    ".": "\033[38;5;248m", "'": "\033[38;5;248m",     # dust, and the brush that painted the picture
    "*": "\033[38;5;220m", ",": "\033[38;5;214m",     # the torches
    "i": "\033[38;5;137m",                           # the torch stick
    "=": "\033[38;5;131m",                            # the rug
}
reset:str = "\033[0m"


def coloursAvailable()->bool:
    """True when the terminal takes ANSI colour: a real terminal, and NO_COLOR unset."""
    res:bool = False
    if sys.stdout.isatty() and "NO_COLOR" not in os.environ:
        if os.name=="nt":
            os.system("")      # turns ANSI codes on in the Windows console
        res = True
    return res


def paint(row:str, colours:bool)->str:
    """Colour one row character by character. Colours off: the row comes back unchanged."""
    res:str = ""
    if not colours:
        res = row
    elif len(row)>0:
        for char in row:
            if char in paints:
                res += paints[char] + char + reset
            else:
                res += char
    return res


def centre(text:str, size:int)->str:
    """Centre a short line in the given width, adding one space on each side in turn."""
    res:str = text
    while len(res)<size:
        res += " "
        if len(res)<size:
            res = " " + res
    return res


def paintingRow(index:int, step:int)->str:
    """One row of the framed picture: rails top and bottom, sides, and the portrait between."""
    res:str = ""
    if index==0 or index==len(faceLines)+1:
        res = "+"
        while len(res)<paintingWidth-1:
            res += "-"
        res += "+"
    else:
        line:str = faceLines[index-1]
        if step>0 and step%blinkEvery==0 and index-1==2:      # the eyes, shut, for one frame in five
            line = "|  -        -  |"
        res = "|" + centre(line, paintingWidth-2) + "|"
    return res


def rowFor(row:int, step:int)->str:
    """One row of the room: wall, plus the picture or a torch if this row carries one."""
    res:list = []
    for column in range(width):
        if row==0 or row==height-1:
            res.append("_")
        elif row%3==0:
            res.append(";")                        # a course of mortar: the wall is built, not poured
        else:
            res.append(":")
    if row>=paintingTop and row<paintingTop+len(faceLines)+2:
        line:str = paintingRow(row-paintingTop, step)
        for i in range(len(line)):
            res[paintingAt+i] = line[i]
    for torch in torches:
        if torch[1]==row:
            res[torch[0]] = torchGlyphs[step%len(torchGlyphs)]
        if torch[1]+1==row:
            res[torch[0]] = "i"                    # the stick the flame sits on
        if torch[1]+2==row:
            res[torch[0]] = "i"
    if row==height-1:                              # the rug, in front of the picture
        res[paintingAt+1] = "."
        for column in range(paintingAt+2, paintingAt+paintingWidth-2):
            res[column] = rugGlyph
        res[paintingAt+paintingWidth-2] = "."
    for mote in motesFor(step):
        if mote[1]==row:
            res[mote[0]] = mote[2]
    return "".join(res)


def motesFor(step:int)->list:
    """Dust drifting along the wall, one column per frame; it wraps inside its own strip."""
    res:list = []
    for i in range(6):
        moves:int = step + i*3
        if i%2==0:                                  # left strip: columns 1 to 11
            column:int = 1 + moves%11
        else:                                       # right strip: columns 38 to 48
            column:int = 38 + moves%11
        row:int = 1 + (i*2 + moves//5)%8
        res.append([column, row, moteGlyphs[i%len(moteGlyphs)]])
    return res


def frame(step:int)->list:
    """The whole room at one moment: every row, all the same width."""
    res:list = []
    for row in range(height):
        res.append(rowFor(row, step))
    return res


def draw(rows:list, colours:bool, moveUp:bool)->None:
    """Print one frame, after walking the cursor back up over the previous one."""
    if moveUp:
        print("\033[" + str(len(rows)) + "A", end="")
    for row in rows:
        print(paint(row, colours))
    sys.stdout.flush()


def ascii_slop()->None:
    """Animate the room: the torches flickering, the dust drifting, the portrait blinking."""
    colours:bool = coloursAvailable()
    rows:list = []
    for step in range(frames):
        rows = frame(step)
        draw(rows, colours, step>0)
        time.sleep(0.16)


if __name__ == "__main__":
    ascii_slop()   # pour tester la scène seule : python ASCII/ascii_slop.py
