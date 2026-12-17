"""AI: The cave gate closing: a stone door in a rock arch, drawn frame by frame.

Same idea as ASCII/ascii_gameover.py - print a frame, send the cursor back up with "\\033[12A",
print the next one over it - but with a little more going on:

  - the closing is eased: 8 frames that start slow and end in a slam, so the stone looks heavy;
  - the leaves are broken rock, one random offset per row, not a straight edge;
  - the Dungeon Master waves in the opening until the gap is too narrow for him;
  - after the slam, the dust it knocks loose falls for 5 frames, motes picked at random;
  - colour when the terminal takes it, plain ASCII otherwise (never a crash, never a blank page).

    from ASCII.ascii_door import ascii_door
    ascii_door()
"""

import os
import random
import sys
import time

width:int = 44
height:int = 7
seam:int = width//2
closing:int = 8                   # frames of the gate moving
dustFrames:int = 5                # frames of dust falling after the slam
impactTime:float = 0.18
dustGlyphs:list = [".", ",", "'", "`"]
figure:list = [" \\(o)/ ", "  | |  ", " /   \\ "]      # the Dungeon Master, waving
paints:dict = {
    "#": "\033[38;5;247m", ":" : "\033[38;5;242m",     # the leaves, two shades of stone
    "_": "\033[38;5;137m", "|": "\033[38;5;137m",      # the arch around them
    "/": "\033[38;5;137m", "\\": "\033[38;5;137m",
    ".": "\033[38;5;223m", ",": "\033[38;5;223m",      # dust, warm like a held torch
    "'": "\033[38;5;223m", "`": "\033[38;5;223m",
    "(": "\033[38;5;253m", "o": "\033[38;5;253m", ")": "\033[38;5;253m",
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


def leaf(size:int)->str:
    """One run of stone: # and : alternating, so the rock has a texture."""
    res:str = ""
    for i in range(size):
        if i%2==0:
            res += "#"
        else:
            res += ":"
    return res


def gapAt(step:int)->int:
    """Opening left at a given closing frame: eased, slow to leave and quick to slam."""
    progress:float = step/(closing-1)
    res:int = round(width*(1 - progress*progress))
    return res


def edgesForRun()->list:
    """One small random offset per row: the leaves are broken rock, not a straight line."""
    res:list = []
    for row in range(height):
        res.append(random.randint(-1, 1))
    return res


def inside(gap:int, row:int, edges:list, dust:list)->str:
    """One interior row: leaves, the gap, the Dungeon Master, and whatever dust is over it."""
    res:list = []
    left:int = (width-gap)//2
    if left>2:
        left += edges[row]          # broken rock, but only where there is rock
    right:int = width - gap - left
    if gap>0:
        for char in leaf(left):
            res.append(char)
        if gap>=9 and row>=2 and row<=4:
            for char in figure[row-2].center(gap):
                res.append(char)
        else:
            for char in " "*gap:
                res.append(char)
        for char in leaf(right):
            res.append(char)
    else:
        for char in leaf(seam-1):
            res.append(char)
        res.append("|")                      # the seam where the two leaves meet
        for char in leaf(width-seam):
            res.append(char)
    for particle in dust:
        if particle[1]==row and particle[0]>=0 and particle[0]<len(res):
            res[particle[0]] = particle[2]
    return "".join(res)


def frame(gap:int, edges:list, dust:list)->list:
    """The whole gate at one moment: twelve rows, all the same width."""
    res:list = []
    res.append(" "*6 + "_"*(width+2))
    res.append(" "*5 + "/" + " "*(width+2) + "\\")
    res.append(" "*4 + "|" + " "*(width+4) + "|")
    for row in range(height):
        res.append(" "*4 + "|" + " "*2 + inside(gap, row, edges, dust) + " "*2 + "|")
    res.append(" "*4 + "|" + "_"*(width+4) + "|")
    res.append(" "*5 + "\\" + "_"*(width+2) + "/")
    return res


def drop(dust:list)->list:
    """One frame of gravity: every mote falls a row, and the ones on the floor vanish."""
    res:list = []
    for particle in dust:
        if particle[1]<height-1:
            res.append([particle[0], particle[1]+1, particle[2]])
    return res


def spawn(dust:list, count:int)->list:
    """A few motes knocked off the seam, at random columns near the middle."""
    res:list = dust
    for i in range(count):
        column:int = seam + random.randint(-8, 8)
        if column<0 or column>=width:
            column = seam
        res.append([column, 0, dustGlyphs[random.randint(0, len(dustGlyphs)-1)]])
    return res


def draw(rows:list, colours:bool, moveUp:bool)->None:
    """Print one frame, after walking the cursor back up over the previous one."""
    if moveUp:
        print("\033[" + str(len(rows)) + "A", end="")
    for row in rows:
        print(paint(row, colours))
    sys.stdout.flush()


def ascii_door()->None:
    """Animate the gate: eased closing, the slam held a beat, then the dust falling."""
    colours:bool = coloursAvailable()
    edges:list = edgesForRun()
    dust:list = []
    rows:list = []
    for step in range(closing):
        rows = frame(gapAt(step), edges, dust)
        draw(rows, colours, step>0)
        time.sleep(0.17 - 0.11*step/(closing-1))     # slow start, quick slam
    rows = frame(0, edges, dust)
    draw(rows, colours, True)
    time.sleep(impactTime)
    for step in range(dustFrames):
        dust = spawn(drop(dust), 2)
        rows = frame(0, edges, dust)
        draw(rows, colours, True)
        time.sleep(0.09)
