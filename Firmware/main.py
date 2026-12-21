import time
import board
import keypad
import rotaryio
import digitalio
import usb_hid

row_pins = (board.GP26, board.GP22, board.GP21, board.GP20, board.GP19)
col_pins = (board.GP0, board.GP1, board.GP2, board.GP3, board.GP4,
            board.GP5, board.GP6, board.GP7, board.GP8, board.GP9,
            board.GP10, board.GP11, board.GP12, board.GP13, board.GP14)
num_cols = 15

matrix = keypad.KeyMatrix(row_pins, col_pins, columns_to_anodes=True, interval=0.005)

# hey there, you will need to swap a and b if the volume goes the wrong way
encoder = rotaryio.IncrementalEncoder(board.GP18, board.GP17)
last_pos = encoder.position

knob = digitalio.DigitalInOut(board.GP16)
knob.pull = digitalio.Pull.UP
knob_was_down = False

codes = {
    "esc": 0x29, "bksp": 0x2A, "tab": 0x2B, "space": 0x2C, "enter": 0x28,
    "-": 0x2D, "=": 0x2E, "[": 0x2F, "]": 0x30, "\\": 0x31,
    ";": 0x33, "'": 0x34, ",": 0x36, ".": 0x37, "/": 0x38,
    "caps": 0x39, "del": 0x4C, "end": 0x4D, "pgup": 0x4B, "pgdn": 0x4E,
    "right": 0x4F, "left": 0x50, "down": 0x51, "up": 0x52,
}

letters = "abcdefghijklmnopqrstuvwxyz"
for i in range(26):
    codes[letters[i]] = 0x04 + i

numbers = "1234567890"
for i in range(10):
    codes[numbers[i]] = 0x1E + i

for i in range(12):
    codes["f" + str(i + 1)] = 0x3A + i

modifiers = {
    "lctrl": 0x01, "lshift": 0x02, "lalt": 0x04, "lgui": 0x08,
    "rctrl": 0x10, "rshift": 0x20, "ralt": 0x40,
}

media = {
    "brightup": 0x6F, "brightdown": 0x70, "playpause": 0xCD,
    "stop": 0xB7, "next": 0xB5, "prev": 0xB6,
    "volup": 0xE9, "voldown": 0xEA, "mute": 0xE2,
}

# this defines a key that sends win + tab as well. i use it a lot to switch between tasks (fn+q)
combos = {"taskview": (modifiers["lgui"], codes["tab"])}

# layer 0
layer0 = [
    ["esc", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "-", "=", "bksp", "del"],
    ["tab", "q", "w", "e", "r", "t", "y", "u", "i", "o", "p", "[", "]", "\\", "brightup"],
    ["caps", "a", "s", "d", "f", "g", "h", "j", "k", "l", ";", "'", None, "enter", "brightdown"],
    ["lshift", "z", "x", "c", "v", "b", "n", "m", ",", ".", "/", "rshift", None, "up", "end"],
    ["lctrl", "fn", "lgui", "lalt", None, None, "space", None, None, None, "ralt", "rctrl", "left", "down", "right"],
]

# layer 1
layer1 = []
for row in layer0:
    layer1.append(row[:])

for i in range(12):
    layer1[0][i + 1] = "f" + str(i + 1)
layer1[1][1] = "taskview"
layer1[1][14] = "pgup"
layer1[2][14] = "pgdn"
layer1[3][13] = "playpause"
layer1[4][12] = "prev"
layer1[4][13] = "stop"
layer1[4][14] = "next"

layers = [layer0, layer1]

keyboard = None
consumer = None
for device in usb_hid.devices:
    if device.usage_page == 0x01 and device.usage == 0x06:
        keyboard = device
    if device.usage_page == 0x0C and device.usage == 0x01:
        consumer = device

held = {}

def send_keys():
    mods = 0
    pressed = []

    for name in held.values():
        if name in modifiers:
            mods = mods | modifiers[name]
        elif name in codes:
            pressed.append(codes[name])
        elif name in combos:
            mods = mods | combos[name][0]
            pressed.append(combos[name][1])

    pressed = pressed[:6]
    while len(pressed) < 6:
        pressed.append(0)

    keyboard.send_report(bytes([mods, 0] + pressed))

def send_media(code):
    consumer.send_report(bytes([code & 0xFF, code >> 8]))

def tap_media(name):
    send_media(media[name])
    time.sleep(0.01)
    send_media(0)

def key_pressed(number):
    row = number // num_cols
    col = number % num_cols

    layer = 0
    if "fn" in held.values():
        layer = 1

    name = layers[layer][row][col]
    if name is None:
        return

    held[number] = name

    if name in media:
        send_media(media[name])
    else:
        send_keys()

def key_released(number):
    name = held.pop(number, None)
    if name is None:
        return

    if name in media:
        send_media(0)
    else:
        send_keys()

while True:
    event = matrix.events.get()
    while event:
        if event.pressed:
            key_pressed(event.key_number)
        else:
            key_released(event.key_number)
        event = matrix.events.get()

    pos = encoder.position
    steps = pos - last_pos
    last_pos = pos
    for i in range(abs(steps)):
        if steps > 0:
            tap_media("volup")
        else:
            tap_media("voldown")

    knob_down = not knob.value
    if knob_down and not knob_was_down:
        tap_media("mute")
    knob_was_down = knob_down

    time.sleep(0.001)

# i have kept this simple. feel free to modify and add more as you like :p
