#!/usr/bin/env python3
"""Hiker Idle Adventure — run with: python main.py"""
import curses
import time
from game import Game
from ui import draw, init_colors

TICK   = 0.1                    # seconds per game tick (10 ticks/sec)
FRAME  = 0.05                   # seconds per render (20 fps)
SPEEDS = [1, 2, 4, 8, 16, 32]  # debug speed multipliers


def run(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.keypad(True)
    init_colors()

    game = Game()
    last_tick = time.time()

    while True:
        now = time.time()

        # Game tick
        if now - last_tick >= TICK:
            game.tick((now - last_tick) * game.speed)
            last_tick = now

        # Input
        try:
            key = stdscr.getch()
        except Exception:
            key = -1

        if key in (ord('q'), ord('Q')):
            break

        elif key == ord(' '):
            game.tap()

        elif key in (ord('a'), ord('A')):
            game.show_achievements = not game.show_achievements

        elif key in (ord('u'), ord('U')):
            game.upg_mode = True

        elif game.upg_mode:
            if key == 27:                       # ESC
                game.upg_mode = False
            elif ord('1') <= key <= ord('9'):
                slot = key - ord('1')
                avail = game.available_upgrades()
                if slot < len(avail):
                    game.buy_upgrade(avail[slot][0])
                game.upg_mode = False
            else:
                game.upg_mode = False           # any other key cancels

        elif key == ord(']'):
            idx = SPEEDS.index(game.speed)
            game.speed = SPEEDS[min(idx + 1, len(SPEEDS) - 1)]

        elif key == ord('['):
            idx = SPEEDS.index(game.speed)
            game.speed = SPEEDS[max(idx - 1, 0)]

        elif ord('1') <= key <= ord('8'):
            game.buy_generator(key - ord('1'))

        draw(stdscr, game)
        time.sleep(FRAME)


def main():
    try:
        curses.wrapper(run)
    except KeyboardInterrupt:
        pass
    print("\nThanks for hiking! See you on the trail. o/")


if __name__ == '__main__':
    main()
