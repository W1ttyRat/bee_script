from input_control import hold, release
from screen import grab_screen
from vision import detect_green
import time

def walk_until_grass(timeout=10):
    start = time.time()
    hold("w")

    while True:
        img = grab_screen()
        if detect_green(img):
            break

        if time.time() - start > timeout:
            break

        time.sleep(0.01)

    release("w")
