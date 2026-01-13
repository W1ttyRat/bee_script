import pydirectinput

def hold(key):
    pydirectinput.keyDown(key)

def release(key):
    pydirectinput.keyUp(key)

def tap(key):
    pydirectinput.press(key)

