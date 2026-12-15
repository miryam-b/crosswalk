"""יוצר תמונה של כביש עם מעבר חציה באמצעות numpy ו-skimage."""

import numpy as np
from skimage import io
from skimage.draw import rectangle

HEIGHT, WIDTH = 800, 600

SIDEWALK_COLOR = (170, 170, 170)
ASPHALT_COLOR = (60, 60, 65)
WHITE = (240, 240, 240)
YELLOW = (240, 200, 40)


def fill_rect(img, top_left, bottom_right, color):
    """צובע מלבן בתמונה. הנקודות הן (שורה, עמודה)."""
    rr, cc = rectangle(start=top_left, end=bottom_right, shape=img.shape[:2])
    img[rr, cc] = color


def create_road_image():
    img = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)

    # מדרכות בשני הצדדים
    img[:, :] = SIDEWALK_COLOR

    # אספלט במרכז
    fill_rect(img, (0, 100), (HEIGHT - 1, 499), ASPHALT_COLOR)

    # רעש קל כדי שהאספלט ייראה אמיתי יותר
    rng = np.random.default_rng(seed=1)
    noise = rng.integers(-12, 13, size=(HEIGHT, 400, 1))
    asphalt = img[:, 100:500].astype(np.int16) + noise
    img[:, 100:500] = np.clip(asphalt, 0, 255).astype(np.uint8)

    # קווי שול לבנים בצידי הכביש
    fill_rect(img, (0, 106), (HEIGHT - 1, 111), WHITE)
    fill_rect(img, (0, 488), (HEIGHT - 1, 493), WHITE)

    # מעבר חציה: פסים לבנים לרוחב הכביש
    crosswalk_top, crosswalk_bottom = 340, 460
    stripe_width, gap = 32, 28
    x = 125
    while x + stripe_width <= 480:
        fill_rect(img, (crosswalk_top, x), (crosswalk_bottom, x + stripe_width), WHITE)
        x += stripe_width + gap

    # קו הפרדה צהוב מקווקו באמצע, לא עובר דרך מעבר החציה
    y = 10
    while y < HEIGHT:
        dash_end = y + 50
        overlaps_crosswalk = dash_end > crosswalk_top - 20 and y < crosswalk_bottom + 20
        if not overlaps_crosswalk:
            fill_rect(img, (y, 297), (dash_end, 303), YELLOW)
        y += 80

    return img


def main():
    img = create_road_image()
    io.imsave("crosswalk.png", img)
    print("התמונה נשמרה בשם crosswalk.png")


if __name__ == "__main__":
    main()