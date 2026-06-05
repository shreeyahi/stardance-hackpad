import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners.keypad import KeysScanner

class Macropad(KMKKeyboard):
    def __init__(self):
        super().__init__()

        #Swtich wiring:
        #SW1 -> D10
        #SW2 -> D9
        #SW# -> D8
        # The other side of every switch connect to GND!
        self.matric = KeysScanner(
            pins=(board.D10, board.D9, board.D8),
            value_when_pressed=False,
            pull=True,
        )

keyboard = Macropad()

#SW1 types A, SW2 types B and SW3 types C
keyboard.keymap = [
    [KC.A, KC.B, KC.C],
]

if __name__ == "__main__":
    keyboard.go()
