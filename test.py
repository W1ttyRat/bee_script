import cv2
from screen import grab_screen, get_screen_size

screen_width, screen_height = get_screen_size()

center_region = {
    "left": screen_width // 2 - 300,
    "top": screen_height // 2 + 120,
    "width": 600,
    "height": 300
}
region = center_region


while True:
    img = grab_screen(region)
    cv2.imshow("screen", img)

    if cv2.waitKey(1) == 27:
        break

cv2.destroyAllWindows()
