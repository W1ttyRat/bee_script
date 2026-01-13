import mss
import numpy as np

sct = mss.mss()
monitor = sct.monitors[1]

def get_screen_size():
    return monitor["width"], monitor["height"]

def grab_screen(region=None):
    if region is None:
        monitor = sct.monitors[1] # Full screen
    else:
        monitor = region
    img = sct.grab(monitor)
    return np.array(img)