from screen import grab_screen
from vision import detect_green

while True:
    img = grab_screen()
    if detect_green(img):
        print("On grass")
