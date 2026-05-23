import curses
import time
from data import GENERATORS, UPGRADES, ACHIEVEMENTS, REGIONS
from utils import format_number

# Color pair IDs
C_YELLOW  = 1
C_GREEN   = 2
C_CYAN    = 3
C_RED     = 4
C_MAGENTA = 5
C_DIM     = 6


def init_colors():
    curses.start_color()
    try:
        curses.use_default_colors()
        bg = -1
    except Exception:
        bg = curses.COLOR_BLACK
    curses.init_pair(C_YELLOW,  curses.COLOR_YELLOW,  bg)
    curses.init_pair(C_GREEN,   curses.COLOR_GREEN,   bg)
    curses.init_pair(C_CYAN,    curses.COLOR_CYAN,    bg)
    curses.init_pair(C_RED,     curses.COLOR_RED,     bg)
    curses.init_pair(C_MAGENTA, curses.COLOR_MAGENTA, bg)
    curses.init_pair(C_DIM,     curses.COLOR_WHITE,   bg)


def _put(win, y, x, text, attr=0):
    h, w = win.getmaxyx()
    if y < 0 or y >= h or x < 0 or x >= w:
        return
    avail = w - x - 1
    if avail <= 0:
        return
    try:
        win.addstr(y, x, text[:avail], attr)
    except curses.error:
        pass


def _hline(win, y, char='-', attr=0):
    h, w = win.getmaxyx()
    if 0 <= y < h:
        try:
            win.hline(y, 0, char, w - 1, attr)
        except curses.error:
            pass


# ------------------------------------------------------------------ sections

def _draw_header(win, game):
    h, w = win.getmaxyx()
    region = REGIONS[game.region]
    title = "  HIKER IDLE ADVENTURE  "
    region_str = f"Region {game.region + 1}/4: {region['name']}  "
    _hline(win, 0, '=', curses.color_pair(C_YELLOW))
    _put(win, 0, max(0, (w - len(title)) // 2), title,
         curses.color_pair(C_YELLOW) | curses.A_BOLD)
    _put(win, 0, max(0, w - len(region_str) - 1), region_str,
         curses.color_pair(C_CYAN))
    _put(win, 0, 1, game.elapsed_str(), curses.color_pair(C_DIM))


def _draw_stats(win, game):
    bonus_pct = round((game.ach_bonus - 1.0) * 100)
    speed_color = C_RED if game.speed > 1 else C_DIM
    speed_bold  = curses.A_BOLD if game.speed > 1 else 0
    parts = [
        (f"  Steps: {format_number(game.steps):<10}", C_CYAN,    0),
        (f"  Hype: {format_number(game.hype):<10}",  C_GREEN,   curses.A_BOLD),
        (f"  /sec: {format_number(game.steps_per_sec):<10}",     C_YELLOW, 0),
        (f"  Taps: {game.tap_count:<7}",              C_DIM,     0),
        (f"  Ach: {game.ach_count()}/{len(ACHIEVEMENTS)} (+{bonus_pct}%)", C_MAGENTA, 0),
        (f"  Speed: {game.speed}x",                  speed_color, speed_bold),
    ]
    x = 0
    for text, color, extra in parts:
        _put(win, 1, x, text, curses.color_pair(color) | extra)
        x += len(text)
    _hline(win, 2, '-', curses.color_pair(C_YELLOW))


def _draw_scene(win, game, popup_text):
    region = REGIONS[game.region]
    scene = region['scene']
    h, w = win.getmaxyx()

    label = f"[ {region['name']} ]"
    _put(win, 3, max(0, (w - len(label)) // 2), label,
         curses.color_pair(C_CYAN) | curses.A_BOLD)

    for i, line in enumerate(scene):
        row = 4 + i
        color = C_GREEN if i < len(scene) - 1 else C_YELLOW
        _put(win, row, max(0, (w - len(line)) // 2), line,
             curses.color_pair(color))

    if popup_text:
        _put(win, 5, max(0, (w - len(popup_text)) // 2), popup_text,
             curses.color_pair(C_YELLOW) | curses.A_BOLD)

    _hline(win, 9, '-', curses.color_pair(C_YELLOW))


def _draw_generators(win, game, row_start, row_end, col_end):
    header = " COMPANIONS"
    keys   = " [1-8 to buy]"
    _put(win, row_start, 0,              header, curses.color_pair(C_YELLOW) | curses.A_BOLD)
    _put(win, row_start, col_end - len(keys) - 1, keys, curses.color_pair(C_DIM))

    for i, gdata in enumerate(GENERATORS):
        row = row_start + 1 + i
        if row >= row_end:
            break
        owned = game.gen_owned[i]
        cost  = game.gen_cost(i)
        prod  = game.gen_production(i)
        can   = game.hype >= cost

        name = gdata['name'][:15].ljust(15)
        line = (f" {i+1}. {name}"
                f" x{owned:<3}"
                f"  {format_number(cost):>8}"
                f"  {format_number(prod):>8}/s")

        if owned == 0:
            attr = curses.color_pair(C_GREEN if can else C_DIM)
        else:
            attr = curses.color_pair(C_GREEN if can else C_CYAN)
        _put(win, row, 0, line, attr)


def _draw_upgrades(win, game, row_start, row_end, col_start):
    header = " UPGRADES"
    keys   = " [U + 1-9]"
    _put(win, row_start, col_start, header,
         curses.color_pair(C_YELLOW) | curses.A_BOLD)
    _, w = win.getmaxyx()
    _put(win, row_start, w - len(keys) - 1, keys, curses.color_pair(C_DIM))

    avail = game.available_upgrades()
    if not avail:
        _put(win, row_start + 1, col_start,
             " (buy companions to unlock upgrades)",
             curses.color_pair(C_DIM))
        return

    for slot, (idx, upg) in enumerate(avail[:9]):
        row = row_start + 1 + slot
        if row >= row_end:
            break
        can  = game.hype >= upg['cost']
        name = upg['name'][:17].ljust(17)
        cost = format_number(upg['cost'])
        line = f" u{slot+1}. {name} {cost:>8}"
        _put(win, row, col_start, line,
             curses.color_pair(C_GREEN if can else C_RED))


def _draw_achievements(win, game, row_start, row_end, col_start):
    total = len(ACHIEVEMENTS)
    header = f" ACHIEVEMENTS  {game.ach_count()}/{total}"
    close  = " [A to close]"
    _put(win, row_start, col_start, header,
         curses.color_pair(C_MAGENTA) | curses.A_BOLD)
    _, w = win.getmaxyx()
    _put(win, row_start, w - len(close) - 1, close, curses.color_pair(C_DIM))

    row = row_start + 1
    for i, ach in enumerate(ACHIEVEMENTS):
        if row >= row_end:
            break
        if game.ach_unlocked[i]:
            mark = "[x]"
            attr = curses.color_pair(C_GREEN)
        else:
            mark = "[ ]"
            attr = curses.color_pair(C_DIM)
        _put(win, row, col_start, f" {mark} {ach['name']}", attr)
        row += 1


def _draw_footer(win, game, footer_row):
    h, w = win.getmaxyx()
    _hline(win, footer_row, '-', curses.color_pair(C_YELLOW))

    if game.upg_mode:
        hint = " Upgrade mode: press 1-9 to select   ESC = cancel"
        _put(win, footer_row + 1, 0, hint,
             curses.color_pair(C_CYAN) | curses.A_BOLD)
    else:
        hint = " [SPACE] Hike  [1-8] Buy  [U+#] Upgrade  [A] Achievements  [[] []] Speed  [Q] Quit"
        _put(win, footer_row + 1, 0, hint[:w - 2], curses.color_pair(C_CYAN))

    game.clean_notifications()
    if game.active_event:
        ev, expiry = game.active_event
        remaining = max(0, int(expiry - game.game_elapsed))
        label = '[+]' if ev['good'] else '[-]'
        color = C_GREEN if ev['good'] else C_RED
        msg = f"  {label} {ev['name']}  ({remaining}s remaining)"
        nx = max(0, (w - len(msg)) // 2)
        if footer_row + 2 < h:
            _put(win, footer_row + 2, 0, ' ' * (w - 1))
            _put(win, footer_row + 2, nx, msg,
                 curses.color_pair(color) | curses.A_BOLD)
    elif game.notifications:
        msg = game.notifications[-1][0]
        nx  = max(0, (w - len(msg)) // 2)
        if footer_row + 2 < h:
            _put(win, footer_row + 2, 0, ' ' * (w - 1))
            _put(win, footer_row + 2, nx, msg,
                 curses.color_pair(C_YELLOW) | curses.A_BOLD)


# ------------------------------------------------------------------ main draw

def draw(stdscr, game):
    try:
        stdscr.erase()
        h, w = stdscr.getmaxyx()

        if h < 20 or w < 60:
            _put(stdscr, 0, 0,
                 "Terminal too small — please resize to at least 60x20.")
            stdscr.refresh()
            return

        col_split  = min(46, w // 2)
        footer_row = h - 4
        gen_start  = 10
        gen_end    = footer_row

        popup_text = None
        if game.tap_popup:
            text, expiry = game.tap_popup
            if time.time() < expiry:
                popup_text = text
            else:
                game.tap_popup = None

        _draw_header(stdscr, game)
        _draw_stats(stdscr, game)
        _draw_scene(stdscr, game, popup_text)
        _draw_generators(stdscr, game, gen_start, gen_end, col_split)

        # Vertical divider
        for row in range(gen_start, gen_end):
            _put(stdscr, row, col_split, '|', curses.color_pair(C_YELLOW))

        if game.show_achievements:
            _draw_achievements(stdscr, game, gen_start, gen_end, col_split + 1)
        else:
            _draw_upgrades(stdscr, game, gen_start, gen_end, col_split + 1)

        _draw_footer(stdscr, game, footer_row)
        stdscr.refresh()
    except curses.error:
        pass
