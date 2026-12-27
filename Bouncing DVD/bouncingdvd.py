import random

import pygame as pg
from pathlib import Path
import subprocess
import keyboard as kb
import sys

RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BROWN = (139, 69, 19)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)

def run_dvd():
    logo_x = 100
    logo_y = 100
    velocity_x = 3
    velocity_y = 3

    pg.init()

    logo_path = Path(__file__).resolve().parent / "dvd-logo.png"
    dvd_logo = pg.image.load(str(logo_path))
    dvd_logo = pg.transform.scale(dvd_logo, (240, 200))

    original_logo = dvd_logo.copy()
    bounding_box = dvd_logo.get_rect()

    screen = pg.display.set_mode((0, 0), pg.FULLSCREEN)
    pg.display.set_caption("Bouncing DVD Logo")
    pg.mouse.set_visible(False)

    clock = pg.time.Clock()

    running = True

    while running:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_ESCAPE:
                    running = False

        logo_x += velocity_x
        logo_y += velocity_y

        bounding_box.topleft = (logo_x, logo_y)

        if bounding_box.left <= 0 or bounding_box.right >= screen.get_width():
            velocity_x *= -1
            dvd_logo = change_image_color(original_logo)  # Change color on horizontal bounce

        if bounding_box.top <= 0 or bounding_box.bottom >= screen.get_height():
            velocity_y *= -1
            dvd_logo = change_image_color(original_logo)  # Change color on vertical bounce

        screen.fill((0, 0, 0))
        screen.blit(dvd_logo, (logo_x, logo_y))

        pg.display.flip()
        clock.tick(60)

    pg.quit()


def run_script_hotkey():
    subprocess.Popen([sys.executable, str(Path(__file__).resolve())],
                     creationflags=subprocess.CREATE_NEW_PROCESS_GROUP)


def change_image_color(img):
    random_color = random.choice([RED, GREEN, BLUE, YELLOW, CYAN, MAGENTA, WHITE, ORANGE, PURPLE, BROWN])
    r,g,b = random_color

    new_img = img.copy()

    color_surface = pg.Surface(img.get_size(), pg.SRCALPHA)
    color_surface.fill((r, g, b, 255))

    new_img.blit(color_surface, (0, 0), special_flags=pg.BLEND_RGBA_MULT)

    return new_img

# IMPORTANT: To work you must configure shell:startup in win + R and add a shortcut to this script in the startup folder.
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "dvd": # check for dvd command line argument
        run_dvd()
    else:
        kb.add_hotkey('ctrl+alt+b',lambda: subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "dvd"]))
        kb.wait('esc')