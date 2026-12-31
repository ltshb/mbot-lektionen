#!/usr/bin/env python3
"""Draw the program listings of the lessons as mBlock-style SVG images.

The text listings in lektionen-mbot/*.md and lektionen-sprites/*.md are the source
of truth. In a lesson, an image link `![...](bilder/NAME.svg)` belongs to the next
fenced code block below it. Every plain ``` block is a program listing and needs
such a link; plans and drawings in words use ```text instead.

    python3 tools/render_blocks.py                  regenerate all images
    python3 tools/render_blocks.py --check          fail if an image or its link is missing,
                                                    or an image is outdated or unused
    python3 tools/render_blocks.py --check-labels   compare BLOCKS with mBlock's official
                                                    German translation files (needs network)

Every line must match a block in BLOCKS that exists in the lesson's track, and every
dropdown value must be a known option. Anything else is an error, so an image can
never show an invented block. Only the Python standard library is needed.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
# Lesson folder: track. The mBot blocks only exist in the mBot track, the sprite blocks
# only in the sprite track.
TRACKS = {ROOT / "lektionen-mbot": "mbot", ROOT / "lektionen-sprites": "figur"}
CDN = "https://res-cdn.makeblock.com/i18n-upload/mblock/web/de/"

# category: (fill, darker fill for round dropdowns, outline)
COLORS = {
    "zeigen": ("#9013fe", "#7d0be3", "#7508d6"),
    "aktion": ("#4a90e2", "#3581d8", "#2f74c4"),
    "fuehlen": ("#4cbfe6", "#33aed8", "#2a9dc4"),
    "ereignisse": ("#ffbf00", "#e6ac00", "#cc9900"),
    "steuerung": ("#ffab19", "#ec9c13", "#cf8b17"),
    "operatoren": ("#59c059", "#46b946", "#389438"),
    "variablen": ("#ff8c1a", "#ff8000", "#db6e00"),
    "listen": ("#ff661a", "#ff5500", "#e64d00"),
    "meine": ("#ff6680", "#ff4d6a", "#ff3355"),
    # The "Servo Pack" device extension; sampled from a screenshot of the IDE.
    "servopack": ("#4eaa83", "#46997a", "#3e8869"),
    # The categories of a sprite (Figur), from the block definitions in mBlock's code.
    "bewegung": ("#4c97ff", "#4280d7", "#3373cc"),
    "aussehen": ("#9966ff", "#855cd6", "#774dcb"),
    "klang": ("#cf63cf", "#c94fc9", "#bd42bd"),
    "figur-fuehlen": ("#5cb1d6", "#47a8d1", "#2e8eb8"),
}
SPRITE_CATEGORIES = {"bewegung", "aussehen", "klang", "figur-fuehlen"}

# Values of colour fields. The child picks them in the colour picker; the names are ours.
PALETTE = {"rot": "#ff0000", "grün": "#00ff00", "blau": "#0000ff", "gelb": "#ffff00", "lila": "#cc33ff"}

NOTES = [n + str(o) for o in range(2, 9) for n in "CDEFGAB" if o < 8 or n in "CD"]
LEDS = ["alle", "links", "rechts"]
PRESSED = ["gedrückt", "loslassen"]
KEYS = ["Leertaste", "Pfeil nach links", "Pfeil nach rechts", "Pfeil nach unten", "Pfeil nach oben"]
PORTS = ["port1", "port2", "port3", "port4"]
SLOTS = ["slot1", "slot2"]
NAME = None  # free name: variable, list, message or sound
# The sprites that the child creates and names in the sprite lessons.
SPRITES = ["Spieler", "Ball", "Tor", "Torwart"]
# Mounted as the cat's head, the servo blocks outside this range.
SERVO_MIN, SERVO_MAX = 15, 165

# NUM fields take numbers only, TEXT fields also lower-case words, STRING fields any text
# (a speech bubble); all of them accept round blocks. ANGLE is a NUM field for the servo
# that only takes numbers from SERVO_MIN to SERVO_MAX. TURN is the arrow ↻ in "drehe ↻ um".
NUM, TEXT, STRING, ANGLE, BOOL, COLOR, FLAG, TURN = (
    "num", "text", "string", "angle", "bool", "color", "flag", "turn")


def menu(options, translations=None, round_=False, names=()):
    """Dropdown. `translations` is the key prefix of its options in the official files,
    `names` are further options that the child creates, such as sprites."""
    return ("menu", options, translations, round_, names)


# (translation key, category, shape, official German label, slots in label order)
# Shapes: hat, stack, c (one mouth), e (if, optionally with else), cap-c (forever), reporter, boolean.
# Labels are copied verbatim from mcore.json (keys mcore_*) and mblock.json (others).
BLOCKS = [
    ("mcore_when_board_launch", "ereignisse", "hat", "wenn mBot (mCore) startet", []),
    ("EVENT_WHENFLAGCLICKED", "ereignisse", "hat", "wenn %1 geklickt wird", [FLAG]),
    ("EVENT_WHENKEYPRESSED", "ereignisse", "hat", "wenn %1 Taste gedrückt wird", [menu(KEYS, "EVENT_WHENKEYPRESSED_")]),
    ("EVENT_WHENBROADCASTRECEIVED", "ereignisse", "hat", "wenn ich %1 empfange", [menu(NAME)]),
    ("EVENT_BROADCASTANDWAIT", "ereignisse", "stack", "sende %1 an alle und warte", [menu(NAME, round_=True)]),
    ("EVENT_BROADCAST", "ereignisse", "stack", "sende %1 an alle", [menu(NAME, round_=True)]),
    ("mcore_show_led", "zeigen", "stack", "[ICON]LED [LED_POSTION] in Farbe [COLOR] einschalten",
     [menu(LEDS, "MCORE_SHOW_LED_TIME_LED_POSTION_"), COLOR]),
    ("mcore_show_led_rgb", "zeigen", "stack",
     "[ICON]Einschalten [LED_POSTION] Licht mit Farbe Rot [R] Grün [G] Blau [B]",
     [menu(LEDS, "MCORE_SHOW_LED_TIME_LED_POSTION_"), NUM, NUM, NUM]),
    # The servo and the RGB LED module are in the "Servo Pack" extension, not in the mBot palette.
    # Their labels come from mcore.json. The extension has its own translations (the English IDE
    # shows "lights up" where mcore.json has "light up"); its German labels are not verified.
    ("mcore_show_external_led_rgb", "servopack", "stack",
     "[ICON]RGB-LED [PORT] leuchtet an Position [LED_POSTION] in den Farben Rot [R] Grün [G] Blau [B]",
     [menu(PORTS), menu(["alle / alles", *"1234"], "MCORE_SHOW_EXTERNAL_LED_TIME_LED_POSTION_"), NUM, NUM, NUM]),
    ("mcore_sound_play_note", "zeigen", "stack", "[ICON] spiele Note [NOTE] für [BEAT] Schläge",
     [menu(NOTES, "MCORE_SOUND_PLAY_NOTE_NOTE_"), NUM]),
    ("mcore_sound_play_hz", "zeigen", "stack", "[ICON]Spiele Ton in Frequenz [HZ] Hz für [TIME] Sek", [NUM, NUM]),
    ("mcore_forward_time", "aktion", "stack", "[ICON]mit [POWER]% Leistung für [TIME] Sekunden vorwärts fahren", [NUM, NUM]),
    ("mcore_backward_time", "aktion", "stack", "[ICON]Rückwärts fahren mit [POWER]% Leistung für [TIME] Sek", [NUM, NUM]),
    ("mcore_turnleft_time", "aktion", "stack", "[ICON] nach links drehen mit [POWER]% Leistung für [TIME] Sek.", [NUM, NUM]),
    ("mcore_turnright_time", "aktion", "stack", "[ICON] nach rechts drehen mit [POWER]% Leistung für [TIME] sek", [NUM, NUM]),
    ("mcore_move", "aktion", "stack", "[ICON] [MOVE_DIRECTION] mit [POWER] % Leistung",
     [menu(["fahre vorwärts", "rückwärts bewegen", "drehe links", "drehe rechts"], "MCORE_MOVE_MOVE_DIRECTION_"), NUM]),
    ("mcore_move_wheel_speed", "aktion", "stack",
     "[ICON]linkes Rad dreht mit [POWER_LEFT]% der Leistung, rechtes Rad mit [POWER_RIGHT] %", [NUM, NUM]),
    ("mcore_move_stop", "aktion", "stack", "[ICON] stoppe Bewegung", []),
    # The ports and slots of the servo, the RGB LED module and the next two sensors have no
    # German translation of their own.
    ("mcore_run_servo", "servopack", "stack", "[ICON]Servo[PORT] [SLOT] auf [DEGREE] Grad eingestellt",
     [menu(PORTS), menu(SLOTS), ANGLE]),
    ("mcore_detect_external_ultrasonic", "fuehlen", "reporter", "[ICON]ultrasonic sensor [PORT] distance(cm)", [menu(PORTS)]),
    ("mcore_event_external_linefollower", "fuehlen", "boolean",
     "[ICON]Ist Linien-Verfolgungs-Sensor [PORT] [LINEFOLLOW_STATE] auf [BLACK_WHITE] gesetzt?",
     [menu(PORTS),
      menu(["linke Seite", "rechte Seite", "alle / alles", "keine"], "MCORE_EVENT_EXTERNAL_LINEFOLLOWER_LINEFOLLOW_STATE_"),
      menu(["schwarz", "weiss"], "MCORE_EVENT_EXTERNAL_LINEFOLLOWER_BLACK_WHITE_")]),
    ("mcore_detect_external_light", "fuehlen", "reporter", "[ICON] Licht-Sensor [PORT] Lichtstärke",
     [menu(["on-board"], "MCORE_DETECT_EXTERNAL_LIGHT_PORT_")]),
    ("mcore_event_board_button_pressed", "fuehlen", "boolean", "[ICON]wenn OnBoard Taste [OPTION]?",
     [menu(PRESSED, "MCORE_EVENT_BOARD_BUTTON_PRESSED_OPTION_")]),
    ("mcore_event_ir_remote", "fuehlen", "boolean", "[ICON][REMOTE_KEY] der IR-Fernbedienung gedrückt?",
     [menu([*"ABCDEF", "nach oben", "nach unten", "links", "rechts", "setzen", *"0123456789"],
           "MCORE_EVENT_IR_REMOTE_REMOTE_KEY_")]),
    ("mcore_detect_timer", "fuehlen", "reporter", "[ICON]Stoppuhr", []),
    ("mcore_reset_timer", "fuehlen", "stack", "[ICON]setze Stoppuhr zurück", []),
    # The blocks of a sprite (Figur). Their dropdowns are round, like the one of "sende".
    ("MOTION_MOVESTEPS", "bewegung", "stack", "gehe %1 Schritte", [NUM]),
    ("MOTION_TURNRIGHT", "bewegung", "stack", "drehe %1 um %2 Grad", [TURN, NUM]),
    ("MOTION_POINTINDIRECTION", "bewegung", "stack", "zeige in Richtung %1", [NUM]),
    ("MOTION_POINTTOWARDS", "bewegung", "stack", "zeige auf %1",
     [menu(["Mauszeiger"], "MOTION_POINTTOWARDS_", round_=True, names=SPRITES)]),
    ("MOTION_GOTOXY", "bewegung", "stack", "gehe zu x:%1 y:%2", [NUM, NUM]),
    ("MOTION_GLIDESECSTOXY", "bewegung", "stack", "gleite in %1 Sekunden nach x: %2 y: %3", [NUM, NUM, NUM]),
    ("MOTION_CHANGEXBY", "bewegung", "stack", "ändere x um %1", [NUM]),
    ("MOTION_CHANGEYBY", "bewegung", "stack", "ändere y um %1", [NUM]),
    ("MOTION_IFONEDGEBOUNCE", "bewegung", "stack", "pralle vom Rand ab", []),
    ("LOOKS_SAYFORSECS", "aussehen", "stack", "gebe %1 für %2 Sekunden aus", [STRING, NUM]),
    ("LOOKS_NEXTCOSTUME", "aussehen", "stack", "nächstes Kostüm", []),
    ("LOOKS_SETSIZETO", "aussehen", "stack", "setze Größe auf %1 %", [NUM]),
    ("SOUND_PLAYUNTILDONE", "klang", "stack", "spiele %1 ganz", [menu(NAME, round_=True)]),
    ("SENSING_KEYPRESSED", "figur-fuehlen", "boolean", "wurde Taste %1 gedrückt?",
     [menu(KEYS, "EVENT_WHENKEYPRESSED_", round_=True)]),
    ("SENSING_TOUCHINGOBJECT", "figur-fuehlen", "boolean", "berührt %1?",
     [menu(["Mauszeiger", "Rand"], "SENSING_TOUCHINGOBJECT_", round_=True, names=SPRITES)]),
    ("CONTROL_WAIT", "steuerung", "stack", "warte %1 Sekunde(n)", [NUM]),
    ("CONTROL_WAITUNTIL", "steuerung", "stack", "warte bis %1", [BOOL]),
    ("CONTROL_REPEATUNTIL", "steuerung", "c", "wiederhole bis %1", [BOOL]),
    ("CONTROL_REPEAT", "steuerung", "c", "wiederhole %1", [NUM]),
    ("CONTROL_FOREVER", "steuerung", "cap-c", "wiederhole fortlaufend", []),
    ("CONTROL_IF", "steuerung", "e", "wenn %1, dann", [BOOL]),
    ("OPERATORS_RANDOM", "operatoren", "reporter", "zufällige Zahl zwischen %1 und %2", [NUM, NUM]),
    ("OPERATORS_ADD", "operatoren", "reporter", "%1 + %2", [NUM, NUM]),
    ("OPERATORS_MULTIPLY", "operatoren", "reporter", "%1 * %2", [NUM, NUM]),
    ("OPERATORS_MOD", "operatoren", "reporter", "%1 mod %2", [NUM, NUM]),
    ("OPERATORS_ROUND", "operatoren", "reporter", "runde %1", [NUM]),
    ("OPERATORS_LT", "operatoren", "boolean", "%1 < %2", [TEXT, TEXT]),
    ("OPERATORS_GT", "operatoren", "boolean", "%1 > %2", [TEXT, TEXT]),
    ("OPERATORS_EQUALS", "operatoren", "boolean", "%1 = %2", [TEXT, TEXT]),
    ("OPERATORS_AND", "operatoren", "boolean", "%1 und %2", [BOOL, BOOL]),
    ("OPERATORS_OR", "operatoren", "boolean", "%1 oder %2", [BOOL, BOOL]),
    ("OPERATORS_NOT", "operatoren", "boolean", "nicht %1", [BOOL]),
    ("DATA_SETVARIABLETO", "variablen", "stack", "setze %1 auf %2", [menu(NAME), TEXT]),
    ("DATA_CHANGEVARIABLEBY", "variablen", "stack", "ändere %1 um %2", [menu(NAME), NUM]),
    ("DATA_ADDTOLIST", "listen", "stack", "füge %1 zu %2 hinzu", [TEXT, menu(NAME)]),
    ("DATA_DELETEALLOFLIST", "listen", "stack", "lösche alle Elemente von %1", [menu(NAME)]),
    ("DATA_ITEMOFLIST", "listen", "reporter", "Element %1 von %2", [NUM, menu(NAME)]),
    ("DATA_LENGTHOFLIST", "listen", "reporter", "Länge von %1", [menu(NAME)]),
]
ELSE = ("CONTROL_ELSE", "sonst")
DEFINE = ("PROCEDURES_DEFINITION", "definiere %1")
LOOPS = {"CONTROL_REPEATUNTIL", "CONTROL_REPEAT", "CONTROL_FOREVER"}


class LessonError(Exception):
    pass


# --- Parsing -----------------------------------------------------------------

class Block:
    def __init__(self, key, cat, shape, parts):
        self.key, self.cat, self.shape, self.parts = key, cat, shape, parts
        self.body, self.else_body = [], None


def label_parts(label, slots):
    """Split an official label into literal strings, icon markers and slots."""
    slots, out = iter(slots), []
    for piece in re.split(r"(\[[A-Z_]+\]|%\d)", label):
        if piece == "[ICON]":
            out.append(("icon", None))
        elif re.fullmatch(r"\[[A-Z_]+\]|%\d", piece):
            out.append(("slot", next(slots)))
        elif piece.strip():
            out.append(("text", piece.strip()))
    if next(slots, None) is not None:
        raise ValueError(f"too many slots for {label!r}")
    return out


TEMPLATES = [(key, cat, shape, label_parts(label, slots)) for key, cat, shape, label, slots in BLOCKS]


def available(key, cat, track):
    """Is the block in the palette of the track? Robot blocks are mcore_*."""
    return not key.startswith("mcore_") if track == "figur" else cat not in SPRITE_CATEGORIES


def prototype(line):
    """Split `definiere piepe (Anzahl) mal` into words and parameter names."""
    pieces = re.split(r"(\([^)]*\))", line.removeprefix("definiere "))
    return [("param", p[1:-1]) if p.startswith("(") else ("text", p.strip()) for p in pieces if p.strip()]


def param(name):
    return ("block", Block("param", "meine", "reporter", [("text", name)]))


def closings(text):
    """Possible end positions of the bracket group that opens at text[0]."""
    opening = text[0]
    if opening == "<":  # "<" is also the less-than sign, so offer every ">"
        return [i for i, c in enumerate(text) if c == ">"]
    closing, depth = {"(": ")", "[": "]"}[opening], 0
    for i, c in enumerate(text):
        depth += (c == opening) - (c == closing)
        if depth == 0:
            return [i]
    return []


class Parser:
    def __init__(self, listing, track):
        self.listing = listing
        self.templates = [t for t in TEMPLATES if available(t[0], t[1], track)]
        self.custom, self.params = [], set()
        self.variables = set(re.findall(r"(?:setze|ändere) \[([^\]]+)\] (?:auf|um) ", listing))
        for line in listing.splitlines():
            if line.startswith("definiere "):
                pieces = prototype(line)
                self.params |= {v for k, v in pieces if k == "param"}
                parts = [("slot", NUM) if k == "param" else (k, v) for k, v in pieces]
                self.custom.append(("custom", "meine", "stack", parts))

    def match(self, parts, text):
        text = text.strip()
        if not parts:
            return None if text else []
        (kind, value), rest = parts[0], parts[1:]
        if kind == "icon":
            tail = self.match(rest, text)
            return None if tail is None else [("icon", None)] + tail
        if kind == "text":
            m = re.match(r"\s+".join(map(re.escape, value.split())), text)
            tail = self.match(rest, text[m.end():]) if m else None
            return None if tail is None else [("text", value)] + tail
        if value == TURN:
            tail = self.match(rest, text[1:]) if text.startswith("↻") else None
            return None if tail is None else [("turn", None)] + tail
        if not text.startswith("(" if value in (NUM, TEXT, STRING, ANGLE) else "<" if value == BOOL else "["):
            return None
        for end in closings(text):
            tail = self.match(rest, text[end + 1:])
            filled = None if tail is None else self.fill(value, text[1:end].strip())
            if filled:
                return [filled] + tail
        return None

    def fill(self, slot, text):
        if slot in (NUM, TEXT, STRING, ANGLE):
            if text in self.params:
                return param(text)
            if text in self.variables:
                return ("block", Block("variable", "variablen", "reporter", [("text", text)]))
            inner = self.find(text, ("reporter",))
            if inner:
                return ("block", inner)
            # Words are lower-case, for example (vor), so a mistyped variable is an error.
            number = r"-?\d+(\.\d+)?"
            allowed = {TEXT: number + r"|[a-zäöüß]+", STRING: r".+"}.get(slot, number)
            if not re.fullmatch(allowed, text):
                return None
            if slot == ANGLE and not SERVO_MIN <= float(text) <= SERVO_MAX:
                raise LessonError(f"servo angle {text} is outside {SERVO_MIN} to {SERVO_MAX}")
            return ("field", text)
        if slot == BOOL:
            inner = self.find(text, ("boolean",))
            return ("block", inner) if inner else None
        if slot == COLOR:
            return ("color", PALETTE[text]) if text in PALETTE else None
        if slot == FLAG:
            return ("flag", None) if text == "grüne Flagge" else None
        _, options, _, round_, names = slot
        ok = (text in options or text in names) if options else text
        return ("rmenu" if round_ else "menu", text) if ok else None

    def find(self, text, shapes):
        for key, cat, shape, parts in self.templates + self.custom:
            if shape in shapes:
                filled = self.match(parts, text)
                if filled is not None:
                    return Block(key, cat, shape, filled)
        return None

    def scripts(self):
        """Parse the listing into scripts, each a list of stacked blocks."""
        lines = [((len(l) - len(l.lstrip())) // 2, l.strip()) for l in self.listing.splitlines() if l.strip()]
        scripts = []
        while lines:
            depth, text = lines[0]
            if depth or text == ELSE[1]:
                raise LessonError(f"unexpected line: {text}")
            first = self.statement(text)
            if first.shape in ("hat", "define"):
                lines.pop(0)
                scripts.append([first] + self.stack(lines, 1))
            else:
                scripts.append(self.stack(lines, 0))
        return scripts

    def statement(self, text):
        if text.startswith("definiere "):
            proto = [param(v) if k == "param" else (k, v) for k, v in prototype(text)]
            return Block("define", "meine", "define", [("text", "definiere"), ("proto", proto)])
        block = self.find(text, ("hat", "stack", "c", "cap-c", "e"))
        if block is None:
            raise LessonError(f"not a known mBlock block: {text}")
        return block

    def stack(self, lines, depth):
        out = []
        while lines and lines[0][0] == depth and lines[0][1] != ELSE[1]:
            text = lines[0][1]
            block = self.statement(text)
            if block.shape in ("hat", "define"):
                if depth:
                    raise LessonError(f"hat block inside a script: {text}")
                break
            if out and out[-1].shape == "cap-c":
                raise LessonError(f"nothing fits below an endless loop: {text}")
            lines.pop(0)
            if block.shape in ("c", "cap-c", "e"):
                block.body = self.stack(lines, depth + 1)
                if block.shape == "e" and lines and lines[0] == (depth, ELSE[1]):
                    lines.pop(0)
                    block.else_body = self.stack(lines, depth + 1)
            out.append(block)
        if lines and lines[0][0] > depth:
            raise LessonError(f"unexpected indentation: {lines[0][1]}")
        return out


# --- Drawing (geometry follows the Scratch 3 block renderer that mBlock uses) ---

SCALE = 0.75
FONT = 16
# Advance widths of Arial Bold (metric-compatible with Helvetica and Liberation Sans).
WIDTHS = {}
for _chars, _w in {
    " ,./Iijl": 278, "!()-:;ft": 333, "#0123456789J_aceksvxyä": 556, "%m": 889, "&ABCDHKNRUÄÜ": 722,
    "'": 238, "*r": 389, "+<=>": 584, "?FLTZbdghnopquöüß": 611, "EPSVXY": 667, "GOQÖw": 778,
    "M": 833, "W": 944, "z": 500,
}.items():
    WIDTHS.update(dict.fromkeys(_chars, _w))

NOTCH = "c2,0 3,1 4,2 l4,4 c1,1 2,2 4,2 h12 c2,0 3,-1 4,-2 l4,-4 c1,-1 2,-2 4,-2"
NOTCH_BACK = "c-2,0 -3,1 -4,2 l-4,4 c-1,1 -2,2 -4,2 h-12 c-2,0 -3,-1 -4,-2 l-4,-4 c-1,-1 -2,-2 -4,-2"
MIN_FIELD, GAP, PAD, MOUTH_X, FOOT = 40, 8, 8, 16, 32


def text_width(text):
    missing = set(text) - WIDTHS.keys()
    if missing:
        raise LessonError(f"add the width of {''.join(sorted(missing))!r} to WIDTHS: {text}")
    return sum(WIDTHS[c] for c in text) * FONT / 1000


def n(value):
    return f"{value:.2f}".rstrip("0").rstrip(".")


def path(d, fill, stroke):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}"/>'


def draw_text(text, x, cy, fill="#fff"):
    # textLength keeps the layout stable when the reader's computer has another font.
    return (f'<text x="{n(x)}" y="{n(cy + 5.6)}" fill="{fill}" textLength="{n(text_width(text))}" '
            f'lengthAdjust="spacingAndGlyphs">{escape(text)}</text>')


def draw_icon(x, cy):
    """A small robot, a simplified version of the picture on mBlock's mBot blocks."""
    return (f'<g transform="translate({n(x)} {n(cy - 9)})" fill="#fff">'
            '<path fill-rule="evenodd" d="M5 0h14a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V2a2 2 0 0 1 2-2z'
            'M8.5 2.2a2.8 2.8 0 1 0 0 5.6a2.8 2.8 0 1 0 0-5.6zM15.5 2.2a2.8 2.8 0 1 0 0 5.6a2.8 2.8 0 1 0 0-5.6z"/>'
            '<circle cx="8.5" cy="5" r="1.2"/><circle cx="15.5" cy="5" r="1.2"/>'
            '<path d="M1 11.5h14v5H1z"/><circle cx="20" cy="14" r="4"/></g>')


def draw_puzzle(x, cy):
    """The puzzle piece that mBlock puts on the blocks of an extension."""
    return (f'<path transform="translate({n(x)} {n(cy - 12)})" fill="#fff" d="M0,4H7.5V2.5a2.5,2.5 0 0 1 5,0V4H20'
            'V11.5H21.5a2.5,2.5 0 0 1 0,5H20V24H12.5V21.5a2.5,2.5 0 0 0 -5,0V24H0V16.5H1a2.5,2.5 0 0 0 0,-5H0z"/>')


def draw_flag(x, cy):
    return (f'<g transform="translate({n(x)} {n(cy - 11)})"><path d="M3 2C8 -1 12 5 20 2V13C12 16 8 10 3 13z" '
            'fill="#4cbf56" stroke="#45993d" stroke-linejoin="round"/>'
            '<path d="M3 1V21" stroke="#45993d" stroke-width="2" stroke-linecap="round"/></g>')


def draw_turn(x, cy):
    """The arrow that turns clockwise in the block "drehe ↻ um ( ) Grad"."""
    return (f'<g transform="translate({n(x)} {n(cy - 12)})" fill="#fff" stroke="#fff" stroke-linejoin="round">'
            '<path d="M5.4 16.5A7 7 0 1 1 18.6 15.4" fill="none" stroke-width="3" stroke-linecap="round"/>'
            '<path d="M22.2 15.6L17.6 19.8L15.6 13.3z" stroke-width="1.5"/></g>')


def draw_loop_arrow(x, cy):
    return (f'<g transform="translate({n(x)} {n(cy - 9)})"><path d="M3 15H11A5 5 0 0 0 16 10V7" fill="none" '
            'stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>'
            '<path d="M10.5 8L16 1.5L21.5 8z" fill="#fff" stroke="#fff" stroke-linejoin="round"/></g>')


def measure_part(part):
    kind, value = part
    if kind == "text":
        return text_width(value), 0
    if kind in ("icon", "turn"):
        return 24, 0
    if kind == "flag":
        return 22, 0
    if kind == "field":
        return max(MIN_FIELD, text_width(value) + 22), 32
    if kind == "color":
        return MIN_FIELD, 32
    if kind in ("menu", "rmenu"):
        return text_width(value) + (44 if kind == "rmenu" else 36), 32
    if kind == "proto":
        width, height = measure_row(value)
        return max(width + 2 * PAD, 64), max(48, height + 16)
    return measure_value(value)


def measure_row(parts):
    sizes = [measure_part(p) for p in parts]
    return sum(w for w, _ in sizes) + GAP * (len(sizes) - 1), max(h for _, h in sizes)


def value_paddings(block, height):
    """Left and right padding of a round or hexagonal block, by what sits at its edge."""
    def pad(kind, value):
        if block.shape == "reporter":
            if kind == "field" or (kind == "block" and value.shape == "reporter"):
                return 4
            return 14
        if kind == "block" and value.shape == "boolean":
            return 12
        return height / 2
    return pad(*block.parts[0]), pad(*block.parts[-1])


def measure_value(block):
    width, height = measure_row(block.parts)
    height = max(32, height) + 8
    left, right = value_paddings(block, height)
    return max(width + left + right, 48), height


def draw_row(parts, x, cy, cat):
    out = []
    fill, dark, stroke = COLORS[cat]
    for part in parts:
        kind, value = part
        width, height = measure_part(part)
        top = cy - height / 2
        if kind == "text":
            out.append(draw_text(value, x, cy))
        elif kind == "icon":
            out.append(draw_puzzle(x, cy) if cat == "servopack" else draw_icon(x, cy))
        elif kind == "flag":
            out.append(draw_flag(x, cy))
        elif kind == "turn":
            out.append(draw_turn(x, cy))
        elif kind == "color":
            out.append(f'<rect x="{n(x)}" y="{n(top)}" width="{n(width)}" height="32" rx="16" fill="{value}" stroke="#fff"/>')
        elif kind == "field":
            out.append(f'<rect x="{n(x)}" y="{n(top)}" width="{n(width)}" height="32" rx="16" fill="#fff" stroke="{stroke}"/>')
            out.append(draw_text(value, x + (width - text_width(value)) / 2, cy, "#575e75"))
        elif kind in ("menu", "rmenu"):
            rx, inset, back = (16, 14, dark) if kind == "rmenu" else (4, 10, fill)
            out.append(f'<rect x="{n(x)}" y="{n(top)}" width="{n(width)}" height="32" rx="{rx}" fill="{back}" stroke="{stroke}"/>')
            out.append(draw_text(value, x + inset, cy))
            out.append(f'<path d="M{n(x + inset + text_width(value) + 7)},{n(cy - 3)} h9 l-4.5,6 z" fill="#fff" '
                       'stroke="#fff" stroke-linejoin="round"/>')
        elif kind == "proto":
            d = (f"M{n(x)},{n(top + 4)} a4,4 0 0 1 4,-4 h8 {NOTCH} H{n(x + width - 4)} a4,4 0 0 1 4,4 V{n(top + height - 4)} "
                 f"a4,4 0 0 1 -4,4 H{n(x + 48)} {NOTCH_BACK} H{n(x + 4)} a4,4 0 0 1 -4,-4 z")
            out.append(path(d, dark, stroke))
            out += draw_row(value, x + PAD, cy, cat)
        else:
            out += draw_value(value, x, cy)
        x += width + GAP
    return out


def draw_value(block, x, cy):
    fill, _, stroke = COLORS[block.cat]
    width, height = measure_value(block)
    r, top = height / 2, cy - height / 2
    start, end = f"M{n(x + r)},{n(top)} H{n(x + width - r)}", f"H{n(x + r)}"
    if block.shape == "reporter":
        d = f"{start} a{n(r)},{n(r)} 0 0 1 0,{n(height)} {end} a{n(r)},{n(r)} 0 0 1 0,{n(-height)} z"
    else:
        d = f"{start} l{n(r)},{n(r)} l{n(-r)},{n(r)} {end} l{n(-r)},{n(-r)} z"
    return [path(d, fill, stroke)] + draw_row(block.parts, x + value_paddings(block, height)[0], cy, block.cat)


def bodies(block):
    if block.shape not in ("c", "cap-c", "e"):
        return []
    return [block.body] if block.else_body is None else [block.body, block.else_body]


def row_height(block):
    extra = 24 if block.shape == "define" else 16
    return max(32, measure_row(block.parts)[1]) + extra


def own_width(block):
    minimum = {"hat": 112, "define": 112, "stack": 64}.get(block.shape, 160)
    return max(measure_row(block.parts)[0] + 2 * PAD, minimum)


def mouth_height(body):
    return max(24, measure_stack(body)[1])


def measure_stack(blocks):
    sizes = [measure_statement(b) for b in blocks]
    return max((w for w, _ in sizes), default=0), sum(h for _, h in sizes)


def measure_statement(block):
    width, height = own_width(block), row_height(block)
    for body in bodies(block):
        width = max(width, MOUTH_X + measure_stack(body)[0])
        height += mouth_height(body) + FOOT
    return width, height


def draw_stack(blocks, x, y):
    out = []
    for block in blocks:
        out += draw_statement(block, x, y)
        y += measure_statement(block)[1]
    return out


def draw_statement(block, x, y):
    fill, _, stroke = COLORS[block.cat]
    right, bottom = x + own_width(block), y + row_height(block)
    corner = f" H{n(right - 4)} a4,4 0 0 1 4,4"
    if block.shape == "hat":
        d = f"M{n(x)},{n(y)} c25,-22 71,-22 96,0{corner}"
    elif block.shape == "define":
        d = f"M{n(x)},{n(y + 20)} a20,20 0 0 1 20,-20 H{n(right - 20)} a20,20 0 0 1 20,20"
    else:
        d = f"M{n(x)},{n(y + 4)} a4,4 0 0 1 4,-4 h8 {NOTCH}{corner}"
    out = draw_row(block.parts, x + PAD, (y + bottom) / 2, block.cat)
    inner = x + MOUTH_X
    for index, body in enumerate(bodies(block)):
        if index:
            # A little below the middle, clear of the bump of the block above.
            out.append(draw_text(ELSE[1], x + PAD, bottom - FOOT / 2 + 4))
        d += f" V{n(bottom - 4)} a4,4 0 0 1 -4,4 H{n(inner + 48)} {NOTCH_BACK} h-8 a4,4 0 0 0 -4,4"
        out += draw_stack(body, inner, bottom)
        bottom += mouth_height(body)
        d += f" V{n(bottom - 4)} a4,4 0 0 0 4,4"
        if not body or body[-1].shape != "cap-c":
            d += f" h8 {NOTCH}"
        d += corner
        bottom += FOOT
    if block.key in LOOPS:
        out.append(draw_loop_arrow(right - 32, bottom - FOOT / 2))
    d += f" V{n(bottom - 4)} a4,4 0 0 1 -4,4"
    if block.shape != "cap-c":
        d += f" H{n(x + 48)} {NOTCH_BACK}"
    d += f" H{n(x + 4)} a4,4 0 0 1 -4,-4 z"
    return [path(d, fill, stroke)] + out


def render(listing, track):
    y, width, out = 2, 0, []
    for script in Parser(listing, track).scripts():
        y += 18 if script[0].shape == "hat" else 0
        out += draw_stack(script, 2, y)
        w, h = measure_stack(script)
        width, y = max(width, w), y + h + 34
    width, height = width + 4, y - 24
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{n(width * SCALE)}" height="{n(height * SCALE)}" '
            f'viewBox="0 0 {n(width)} {n(height)}" font-family="\'Helvetica Neue\', Helvetica, Arial, sans-serif" '
            f'font-size="{FONT}" font-weight="bold">\n' + "\n".join(out) + "\n</svg>\n")


# --- Commands ------------------------------------------------------------------

FENCE = re.compile(r"^```(\w*)\n(.*?)^```$", re.S | re.M)
IMAGE = re.compile(r"\]\((bilder/[\w-]+\.svg)\)")


def images():
    """Yield (svg path, svg text) for every program listing in the lessons."""
    for lessons, track in TRACKS.items():
        for lesson in sorted(lessons.glob("*.md")):
            text, start = lesson.read_text(encoding="utf-8"), 0
            try:
                for fence in FENCE.finditer(text):
                    links, start = IMAGE.findall(text, start, fence.start()), fence.end()
                    line = text.count("\n", 0, fence.start()) + 1
                    if fence[1]:  # ```text: a plan or a drawing, not a program
                        if links:
                            raise LessonError(f"{links[-1]} is above a ```{fence[1]} block in line {line}")
                    elif len(links) != 1:
                        raise LessonError(f"the program listing in line {line} needs one image link above it")
                    else:
                        yield lessons / links[0], render(fence[2], track)
                if leftover := IMAGE.search(text, start):
                    raise LessonError(f"no program listing below {leftover[1]}")
            except LessonError as error:
                raise LessonError(f"{lesson.relative_to(ROOT)}: {error}") from None


def check_labels():
    official = {}
    for name in ("mblock", "mcore"):
        with urllib.request.urlopen(f"{CDN}{name}.json", timeout=30) as response:
            official.update(json.load(response))
    labels = [(block[0], block[3]) for block in BLOCKS] + [ELSE, DEFINE]
    errors = [f"{key}: {official.get(key)!r} is not {label!r}" for key, label in labels
              if official.get(key, "").replace("？", "?") != label]
    for key, _, _, _, slots in BLOCKS:
        for slot in slots:
            if isinstance(slot, tuple) and slot[2]:
                known = {v for k, v in official.items() if k.startswith(slot[2])}
                errors += [f"{key}: unknown option {o!r}" for o in slot[1] if o not in known]
    print(f"{len(labels)} labels")
    return errors


def main(args):
    if args == ["--check-labels"]:
        errors = check_labels()
    elif args in ([], ["--check"]):
        wanted, errors = {}, []
        for target, svg in images():
            if target in wanted:
                errors.append(f"image used for two listings: {target.relative_to(ROOT)}")
            wanted[target] = svg
        unused = {p for lessons in TRACKS for p in (lessons / "bilder").glob("*.svg")} - set(wanted)
        errors += [f"unused image: {p.relative_to(ROOT)}" for p in sorted(unused)]
        for target, svg in wanted.items():
            if not args:
                target.parent.mkdir(exist_ok=True)
                target.write_text(svg, encoding="utf-8")
            elif not target.exists() or target.read_text(encoding="utf-8") != svg:
                errors.append(f"missing or outdated: {target.relative_to(ROOT)}")
        print(f"{len(wanted)} images")
    else:
        sys.exit(__doc__)
    if errors:
        sys.exit("\n".join(errors))
    print("OK")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except LessonError as problem:
        sys.exit(str(problem))
