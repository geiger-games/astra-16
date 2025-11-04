
import os

# check if pygame is installed
try:
    import pygame
except ImportError:
    os.system("pip install pygame")
    import pygame

pygame.init()
pygame.mixer.init()

text_buffer = """IYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYO
Uastra-16|an astronomical technological leapU
PYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYA
@ write
"""
program_buffer = ""

# zapfont atlas details
TILE_W, TILE_H = 8 * 3, 10 * 3
CHAR_W, CHAR_H = 60, 32
GRID_COLS, GRID_ROWS = 16, 16

WIDTH = TILE_W * CHAR_W
HEIGHT = (TILE_H * CHAR_H) + 8
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
CLOCK = pygame.time.Clock()

ATLAS = pygame.transform.scale_by(pygame.image.load("zapfont.png").convert_alpha(), 3)

def getchar(pos, atlas=ATLAS):
    """return a pygame surface for the glyph at grid position (x, y) (pygame.Coordinate)"""
    x = pos[0]
    y = pos[1]
    rect = pygame.Rect(x * TILE_W, y * TILE_H, TILE_W, TILE_H)
    return atlas.subsurface(rect).copy()

CHARMAP = {
    " ": (0, 0),

    # A–Z (row 0 and 1)
    "a": (1, 0), "b": (2, 0), "c": (3, 0), "d": (4, 0), "e": (5, 0), "f": (6, 0), "g": (7, 0), "h": (8, 0), "i": (9, 0), "j": (10, 0), "k": (11, 0), "l": (12, 0), "m": (13, 0), "n": (14, 0), "o": (15, 0),
    "p": (0, 1), "q": (1, 1), "r": (2, 1), "s": (3, 1), "t": (4, 1), "u": (5, 1), "v": (6, 1), "w": (7, 1), "x": (8, 1), "y": (9, 1), "z": (10, 1),

    # numbers 0–9
    "0": (11, 1), "1": (12, 1), "2": (13, 1), "3": (14, 1), "4": (15, 1),
    "5": (0, 2), "6": (1, 2), "7": (2, 2), "8": (3, 2), "9": (4, 2),

    # punctuation / symbols (partial)
    ".": (5, 2),
    "!": (6, 2),
    "?": (7, 2),
    ",": (8, 2),
    ":": (9, 2),
    "(": (10, 2),
    ")": (11, 2),
    "$": (12, 2),
    "\\": (13, 2),
    "/": (14, 2),
    "[": (15, 2),
    "]": (0, 3),
    "{": (1, 3),
    "}": (2, 3),
    "\"": (3, 3),
    "'": (4, 3),
    "|": (5, 3),
    ";": (6, 3),
    "-": (7, 3),
    "+": (8, 3),
    "*": (9, 3),
    "=": (10, 3),
    "_": (11, 3),
    "#": (12, 3),
    "^": (13, 3),
    "&": (14, 3),
    "%": (15, 3),
    
    # glyphs hell yea
    "Q": (0, 8), "W": (1, 8), "E": (2, 8), "R": (3, 8), "T": (4, 8),
    "Y": (5, 8), "U": (6, 8), "I": (7, 8), "O": (8, 8), "P": (9, 8),
    "A": (10, 8), "S": (11, 8), "D": (12, 8), "F": (13, 8), "G": (14, 8), "H": (15, 8),

    # and of course, our special ⚡
    "@": (15, 15),
}

keymap = {
    pygame.K_LEFTBRACKET: "[",
    pygame.K_RIGHTBRACKET: "]",
    pygame.K_SEMICOLON: ";",
    pygame.K_MINUS: "-",
    pygame.K_SLASH: "/",
    pygame.K_BACKSLASH: "\\",
    pygame.K_PERIOD: ".",
    pygame.K_COMMA: ",",
    pygame.K_QUOTE: "'",
    pygame.K_SPACE: " ",
    pygame.K_MINUS: "-",
    pygame.K_EQUALS: "=",
}
for char in CHARMAP.keys():
    if char.isalpha() and char.islower():
        keymap[getattr(pygame, f'K_{char.lower()}')] = char
    elif char.isdigit():
        keymap[getattr(pygame, f'K_{char}')] = char
keymap[pygame.K_SPACE] = ' '
keymap[pygame.K_RETURN] = '\n'
keymap[pygame.K_KP_ENTER] = '\n'

def printchar(char, pos) -> bool:
    if char not in CHARMAP: return
    x = pos[0]
    y = pos[1]

    overflow = (x // CHAR_W) > 0
    y += x // CHAR_W
    x %= CHAR_W
    if not (0 <= y <= CHAR_H - 1): return
    WIN.blit(getchar(CHARMAP[char]), (x * TILE_W, (y * TILE_H) + 8))
    return overflow

def printrow(string, row, offset: int = 0) -> bool:
    overflow = False
    for col, char in enumerate(string):
        overflow = printchar(char, (col + offset, row))
    return overflow

def display(string, offset: tuple = (0, 0)) -> None:
    xoff = offset[0]
    yoff = offset[1]
    overflow_offset = 0
    for row, trow in enumerate(string.split("\n")):
        overflow_offset += int(printrow(trow, row + yoff + overflow_offset, xoff) or False)

def run_prog(contents: str) -> None:
    global text_buffer
    lines = contents.split("\n")
    length = len(lines)
    pc = 0
    x = 0
    y = 0
    while pc < length:
        line = lines[pc].split("|")
        cmd = line[0]
        if cmd == "echo":
            text_buffer += "\n" + \
                line[1] \
                    .replace("$x", str(x)) \
                    .replace("$y", str(y))
        elif cmd == "loadx":
            x = int(line[1])
        elif cmd == "loady":
            y = int(line[1])
        elif cmd == "addxy":
            x += y
        elif cmd == "subxy":
            x -= y
        elif cmd == "clear":
            text_buffer = ""
        pc += 1

dt = 1

# play startup
pygame.mixer.music.load("startup.wav")
pygame.mixer.music.play()

pygame.key.set_repeat(300, 30) # when u hold down it just keeps repeating :D

running = True
while running:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            added_char = keymap.get(event.key)
            if added_char:
                # of course it doesn't handle shifted keys -_-
                if added_char == "\\" and event.mod & pygame.KMOD_SHIFT: added_char = "|"
                elif added_char == "1" and event.mod & pygame.KMOD_SHIFT: added_char = "!"
                elif added_char == "2" and event.mod & pygame.KMOD_SHIFT: added_char = "@"
                elif added_char == "3" and event.mod & pygame.KMOD_SHIFT: added_char = "#"
                elif added_char == "4" and event.mod & pygame.KMOD_SHIFT: added_char = "$"
                elif added_char == "5" and event.mod & pygame.KMOD_SHIFT: added_char = "%"
                elif added_char == "6" and event.mod & pygame.KMOD_SHIFT: added_char = "^"
                elif added_char == "7" and event.mod & pygame.KMOD_SHIFT: added_char = "&"
                elif added_char == "8" and event.mod & pygame.KMOD_SHIFT: added_char = "*"
                elif added_char == "9" and event.mod & pygame.KMOD_SHIFT: added_char = "("
                elif added_char == "0" and event.mod & pygame.KMOD_SHIFT: added_char = ")"
                elif added_char == "=" and event.mod & pygame.KMOD_SHIFT: added_char = "+"
                elif added_char == "-" and event.mod & pygame.KMOD_SHIFT: added_char = "_"
                elif added_char == ";" and event.mod & pygame.KMOD_SHIFT: added_char = ":"
                elif added_char == "'" and event.mod & pygame.KMOD_SHIFT: added_char = "\""
                elif added_char == "[" and event.mod & pygame.KMOD_SHIFT: added_char = "{"
                elif added_char == "]" and event.mod & pygame.KMOD_SHIFT: added_char = "}"
                elif added_char == "/" and event.mod & pygame.KMOD_SHIFT: added_char = "?"
                elif (event.mod & pygame.KMOD_SHIFT) and added_char.isalpha(): added_char = added_char.upper()

                elif added_char == "\n":
                    last_line = text_buffer.split("\n")[-1]
                    if last_line == "run" and program_buffer:
                        run_prog(program_buffer)
                    elif last_line.startswith("savefile") and program_buffer:
                        file_arg = last_line.split("|")[1]
                        with open(file_arg, "w") as f:
                            f.write(program_buffer)
                    elif last_line.startswith("save") and "_prg" in text_buffer:
                        program_buffer = text_buffer[text_buffer.index("_prg"):text_buffer.index("prg_") + 5]
                    elif last_line.startswith("loadfile"):
                        file_arg = last_line.split("|")[1]
                        try:
                            with open(file_arg, "r") as f:
                                program_buffer = f.read()
                        except:
                            text_buffer += "\nfile doesn't exist"
                text_buffer += added_char
            elif event.key == pygame.K_BACKSPACE:
                text_buffer = text_buffer[:-1]
    
    WIN.fill((0, 0, 0))
    lines = len(text_buffer.split("\n"))
    display(text_buffer, (0, -max(0, lines - CHAR_H)))
    
    pygame.display.update()
    
    dt = CLOCK.tick(60)

pygame.quit()