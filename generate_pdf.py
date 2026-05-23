#!/usr/bin/env python3
"""Generate the Hiker Idle Adventure game guide PDF."""

from fpdf import FPDF, XPos, YPos
from data import GENERATORS, UPGRADES, ACHIEVEMENTS, REGIONS
from utils import format_number

# ── Colour palette ──────────────────────────────────────────────────────────────
GN  = (34,  85,  34)    # dark green   - section headers
GM  = (76, 140,  60)    # mid green    - table headers / accents
GL  = (225, 245, 220)   # light green  - alt row tint
OR  = (200,  90,   5)   # orange       - Hype highlights
OL  = (255, 238, 215)   # light orange
BL  = (25,  65, 125)    # blue         - Steps highlights
LL  = (218, 232, 250)   # light blue
GR  = (247, 247, 247)   # row alt gray
G2  = (175, 175, 175)   # mid gray
BK  = (35,  35,  35)    # near-black text
WH  = (255, 255, 255)   # white
PU  = (90,  45, 130)    # purple       - region unlocks category


# ── Helpers ─────────────────────────────────────────────────────────────────────

def _effect(eff):
    t = eff['type']
    if t == 'gen_mult':
        return f"x{int(eff['mult'])} {GENERATORS[eff['gen']]['name']}"
    if t == 'tap_mult':
        return f"x{int(eff['mult'])} tap power"
    if t == 'global_mult':
        return f"x{eff['mult']} ALL companions"
    return ''


def _unlock(cond):
    t = cond['type']
    if t == 'gen_owned':
        return f"Own {cond['amount']}x {GENERATORS[cond['gen']]['name']}"
    if t == 'taps':
        return f"{cond['amount']:,} taps performed"
    if t == 'total_steps':
        return f"{format_number(cond['amount'])} total steps"
    return ''


def _ach_cond(cond):
    t = cond['type']
    if t == 'total_steps':
        return f"Earn {format_number(cond['amount'])} steps"
    if t == 'taps':
        return f"Tap {cond['amount']:,} times"
    if t == 'any_gen':
        return f"Own {cond['amount']}x of any companion"
    if t == 'region':
        return f"Reach {REGIONS[cond['index']]['name']}"
    return ''


# ── PDF class ───────────────────────────────────────────────────────────────────

class GamePDF(FPDF):

    def header(self):
        if self.page_no() == 1:
            return
        self.set_fill_color(*GN)
        self.rect(0, 0, 210, 9, 'F')
        self.set_font('Helvetica', 'B', 8)
        self.set_text_color(*WH)
        self.set_xy(0, 2)
        self.cell(210, 5, 'HIKER IDLE ADVENTURE  |  Complete Game Guide',
                  align='C', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_text_color(*BK)

    def footer(self):
        self.set_y(-13)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(*G2)
        self.cell(0, 6, f'Page {self.page_no()}', align='C',
                  new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_text_color(*BK)

    # ── Layout helpers ──────────────────────────────────────────────────────────

    def section(self, title, bg=GN):
        self.ln(4)
        y = self.get_y()
        self.set_fill_color(*bg)
        self.rect(15, y, 180, 11, 'F')
        self.set_font('Helvetica', 'B', 13)
        self.set_text_color(*WH)
        self.set_xy(19, y + 2)
        self.cell(0, 7, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_text_color(*BK)
        self.ln(3)

    def subsection(self, title, bg=GM):
        self.ln(2)
        y = self.get_y()
        self.set_fill_color(*bg)
        self.rect(15, y, 180, 8, 'F')
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(*WH)
        self.set_xy(19, y + 1)
        self.cell(0, 6, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_text_color(*BK)
        self.ln(1)

    def body(self, text, size=10):
        self.set_font('Helvetica', '', size)
        self.set_text_color(*BK)
        self.multi_cell(0, 5.5, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    def rule(self, color=G2):
        y = self.get_y() + 2
        self.set_draw_color(*color)
        self.line(15, y, 195, y)
        self.set_draw_color(0, 0, 0)
        self.ln(5)

    def th(self, cols, widths, bg=GM):
        self.set_fill_color(*bg)
        self.set_text_color(*WH)
        self.set_font('Helvetica', 'B', 9)
        for col, w in zip(cols, widths):
            self.cell(w, 7, col, border=0,
                      new_x=XPos.RIGHT, new_y=YPos.TOP, align='C', fill=True)
        self.ln(7)
        self.set_text_color(*BK)

    def tr(self, cells, widths, aligns=None, alt=False, alt_color=GR):
        if aligns is None:
            aligns = ['L'] * len(cells)
        fill = alt
        if fill:
            self.set_fill_color(*alt_color)
        self.set_font('Helvetica', '', 8.5)
        self.set_text_color(*BK)
        for val, w, align in zip(cells, widths, aligns):
            self.cell(w, 6, str(val), border=0,
                      new_x=XPos.RIGHT, new_y=YPos.TOP,
                      align=align, fill=fill)
        self.ln(6)


# ── Page builders ────────────────────────────────────────────────────────────────

def page_cover(pdf):
    pdf.add_page()

    # Green header band
    pdf.set_fill_color(*GN)
    pdf.rect(0, 0, 210, 78, 'F')

    # Mountain silhouette
    pdf.set_draw_color(90, 150, 80)
    pdf.set_line_width(1.0)
    pts = [(15,78),(55,42),(80,62),(105,28),(135,55),(165,38),(195,78)]
    for i in range(len(pts)-1):
        pdf.line(*pts[i], *pts[i+1])
    pdf.set_line_width(0.2)

    # Star / summit marker
    pdf.set_fill_color(*OR)
    pdf.rect(102, 23, 6, 6, 'F')

    # Title
    pdf.set_font('Helvetica', 'B', 34)
    pdf.set_text_color(*WH)
    pdf.set_xy(0, 12)
    pdf.cell(210, 15, 'HIKER IDLE ADVENTURE',
             align='C', new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Tagline
    pdf.set_font('Helvetica', 'I', 15)
    pdf.set_text_color(195, 240, 195)
    pdf.set_xy(0, pdf.get_y() + 1)
    pdf.cell(210, 9, 'The trail never ends. Neither does the Hype.',
             align='C', new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Hiker ASCII art
    pdf.set_font('Courier', 'B', 22)
    pdf.set_text_color(*WH)
    for line in [r'  o/', r' /|\ ', r' / \ ']:
        pdf.set_xy(0, pdf.get_y() + 3)
        pdf.cell(210, 8, line, align='C', new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Orange accent stripe
    pdf.set_fill_color(*OR)
    pdf.rect(0, 78, 210, 5, 'F')

    # Badge
    pdf.set_fill_color(*OR)
    pdf.rect(60, 91, 90, 11, 'F')
    pdf.set_font('Helvetica', 'B', 11)
    pdf.set_text_color(*WH)
    pdf.set_xy(60, 93)
    pdf.cell(90, 7, 'COMPLETE GAME GUIDE', align='C',
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Intro paragraph
    pdf.set_text_color(*BK)
    pdf.set_xy(18, 114)
    pdf.set_font('Helvetica', '', 11)
    pdf.multi_cell(174, 6,
        "Hiker Idle Adventure is a terminal-based idle / incremental game where you "
        "build a hiking community one step at a time. Tap to walk, recruit companions, "
        "unlock upgrades, and let your growing team rack up steps and Hype automatically. "
        "Progress from a quiet Forest Trail to the majestic Summit across four scenic regions.",
        align='J', new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.ln(8)

    # At-a-glance box
    box_y = pdf.get_y()
    pdf.set_fill_color(*GL)
    pdf.set_draw_color(*GM)
    pdf.rect(18, box_y, 174, 57, 'FD')
    pdf.set_draw_color(0, 0, 0)

    pdf.set_font('Helvetica', 'B', 10)
    pdf.set_text_color(*GN)
    pdf.set_xy(22, box_y + 4)
    pdf.cell(0, 6, 'AT A GLANCE', new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_draw_color(*GM)
    pdf.line(22, pdf.get_y() + 1, 192, pdf.get_y() + 1)
    pdf.set_draw_color(0, 0, 0)
    pdf.ln(4)

    facts = [
        ('Companion tiers',  '8    -    Hiking Buddy  through  Summit Legend'),
        ('Upgrades',         '21  one-time milestone-unlocked production boosts'),
        ('Achievements',     f'{len(ACHIEVEMENTS)}   -  each grants +1% permanent production bonus'),
        ('Trail regions',    '4    -    Forest  >  Hills  >  Mountains  >  Summit'),
        ('Currencies',       'Steps (lifetime score)   +   Hype (spendable)'),
        ('Platform',         'Python 3 + curses   -   runs in any terminal / CMD window'),
    ]
    for k, v in facts:
        pdf.set_xy(22, pdf.get_y())
        pdf.set_font('Helvetica', 'B', 9.5)
        pdf.set_text_color(*GN)
        pdf.cell(50, 6, k, new_x=XPos.RIGHT, new_y=YPos.TOP)
        pdf.set_font('Helvetica', '', 9.5)
        pdf.set_text_color(*BK)
        pdf.cell(0, 6, v, new_x=XPos.LMARGIN, new_y=YPos.NEXT)


def page_how_to_play(pdf):
    pdf.add_page()

    pdf.section('How to Play')
    pdf.body(
        "Hiker Idle Adventure runs entirely in a terminal window. The core loop is: "
        "tap to earn your first Hype, spend Hype to recruit companions, then let your "
        "team generate Steps and Hype automatically. As your production grows, "
        "new companions, upgrades, and trail regions unlock."
    )

    # Controls
    pdf.section('Controls', bg=BL)
    ww = [32, 148]
    pdf.th(['Key', 'Action'], ww, bg=BL)
    controls = [
        ('SPACE',      'Tap the hiker  -  earns Steps (score) AND Hype (spendable currency)'),
        ('1  -  8',    'Buy one unit of companion tier 1 through 8'),
        ('U  then  1-9','Enter upgrade mode, then press a digit to buy that upgrade slot'),
        ('A',          'Toggle the Achievements panel on / off'),
        ('ESC',        'Cancel upgrade mode without buying'),
        ('Q',          'Quit the game'),
    ]
    for i, (k, v) in enumerate(controls):
        pdf.tr([k, v], ww, aligns=['C', 'L'], alt=bool(i % 2))

    pdf.ln(4)

    # Two-currency section
    pdf.section('The Two Currencies')

    BOX_Y = pdf.get_y()
    BOX_H = 46

    # Steps box (left)
    pdf.set_fill_color(*LL)
    pdf.rect(15, BOX_Y, 85, BOX_H, 'F')
    pdf.set_draw_color(*BL)
    pdf.rect(15, BOX_Y, 85, BOX_H, 'D')
    pdf.set_draw_color(0, 0, 0)
    pdf.set_font('Helvetica', 'B', 12)
    pdf.set_text_color(*BL)
    pdf.set_xy(19, BOX_Y + 4)
    pdf.cell(77, 7, 'STEPS  (Score)',
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('Helvetica', '', 9)
    pdf.set_text_color(*BK)
    pdf.set_xy(19, BOX_Y + 13)
    pdf.multi_cell(77, 5,
        "Your lifetime hiking achievement.\n"
        "Earned by tapping and by every companion every second.\n\n"
        "NEVER decreases  -  it is a pure score.\n"
        "Used to trigger region unlocks and achievements.",
        new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Hype box (right)
    pdf.set_fill_color(*OL)
    pdf.rect(110, BOX_Y, 85, BOX_H, 'F')
    pdf.set_draw_color(*OR)
    pdf.rect(110, BOX_Y, 85, BOX_H, 'D')
    pdf.set_draw_color(0, 0, 0)
    pdf.set_font('Helvetica', 'B', 12)
    pdf.set_text_color(*OR)
    pdf.set_xy(114, BOX_Y + 4)
    pdf.cell(77, 7, 'HYPE  (Spendable)',
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font('Helvetica', '', 9)
    pdf.set_text_color(*BK)
    pdf.set_xy(114, BOX_Y + 13)
    pdf.multi_cell(77, 5,
        "Your social influence as a hiker.\n"
        "People follow you  -  and you spend that following to recruit companions and buy gear.\n\n"
        "CAN decrease when spent.\n"
        "Earned at exactly the same rate as Steps.",
        new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_y(BOX_Y + BOX_H + 6)
    pdf.set_text_color(*BK)

    # Tips
    pdf.section('Quick Tips', bg=OR)
    tips = [
        "Tap early and often  -  tap upgrades double your per-tap earnings and unlock at just 10, 100, and 1000 taps.",
        "Buy just 1 of a new companion tier to immediately unlock its first upgrade (which doubles its output).",
        "Global multipliers (Trail Fever, Mountain Madness) are rare but affect ALL companions  -  prioritise them.",
        "Region unlocks are completely FREE. They trigger automatically when your step score reaches the threshold.",
        f"Collect all {len(ACHIEVEMENTS)} achievements for a permanent +{len(ACHIEVEMENTS)}% bonus stacked on top of everything else.",
    ]
    for tip in tips:
        pdf.set_font('Helvetica', 'B', 10)
        pdf.set_text_color(*OR)
        pdf.set_xy(15, pdf.get_y())
        pdf.cell(8, 6, '>', new_x=XPos.RIGHT, new_y=YPos.TOP)
        pdf.set_font('Helvetica', '', 9.5)
        pdf.set_text_color(*BK)
        pdf.multi_cell(172, 5.5, tip, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(1)


def page_companions(pdf):
    pdf.add_page()

    pdf.section('Companions')
    pdf.body(
        "Companions automatically produce Steps and Hype every second. "
        "You can own unlimited numbers of each tier. Each unit of the same tier "
        "costs 10% more than the previous purchase."
    )
    pdf.body("Cost formula:   next cost = base cost  x  1.10 ^ (units already owned)", size=9)

    flavours = [
        'Your first friend on the trail',
        'Knows all the shortcuts',
        'Turns every walk into an adventure',
        'Covers more ground, knows the terrain',
        'A whole group hitting the trails',
        'Serious mountaineers',
        'Scientists mapping unknown paths',
        'A mythic hiker who never stops',
    ]

    ww = [8, 40, 26, 26, 80]
    pdf.th(['#', 'Name', 'Base Cost (Hype)', 'Base /sec', 'Flavour'], ww)
    for i, (gen, flair) in enumerate(zip(GENERATORS, flavours)):
        pdf.tr([
            str(i + 1),
            gen['name'],
            format_number(gen['base_cost']),
            format_number(gen['base_prod']) + '/s',
            flair,
        ], ww, aligns=['C', 'L', 'R', 'R', 'L'], alt=bool(i % 2))

    pdf.ln(5)
    pdf.section('Production Scaling Example', bg=GM)
    lines = [
        ('10 Hiking Buddies (no upgrades)',           '10 x 0.10 /s = 1.00 /s'),
        ('+ Trail Snacks upgrade (x2)',                '10 x 0.10 x 2 = 2.00 /s'),
        ("+ Buddy's New Boots upgrade (x2 again)",    '10 x 0.10 x 4 = 4.00 /s'),
        ('+ Trail Fever global upgrade (x1.5)',        '10 x 0.10 x 4 x 1.5 = 6.00 /s'),
    ]
    ww2 = [110, 70]
    pdf.th(['Scenario', 'Output'], ww2, bg=GM)
    for i, (scenario, result) in enumerate(lines):
        pdf.tr([scenario, result], ww2, aligns=['L', 'R'], alt=bool(i % 2))

    pdf.ln(4)
    pdf.body(
        "Upgrades multiply output permanently and stack multiplicatively. "
        "Buying a new tier's first upgrade costs only a small amount of Hype "
        "relative to the tier's base cost  -  always buy the first upgrade immediately.",
        size=9
    )


def page_upgrades(pdf):
    pdf.add_page()

    pdf.section('Upgrades')
    pdf.body(
        "Upgrades are one-time Hype purchases that permanently boost production. "
        "An upgrade becomes available in the right panel once you meet its unlock "
        "condition. Effects are multiplicative and permanent."
    )

    ww = [52, 26, 54, 48]
    pdf.th(['Upgrade Name', 'Cost (Hype)', 'Unlock Condition', 'Effect'], ww)
    for i, upg in enumerate(UPGRADES):
        pdf.tr([
            upg['name'],
            format_number(upg['cost']),
            _unlock(upg['unlock']),
            _effect(upg['effect']),
        ], ww, aligns=['L', 'R', 'L', 'L'], alt=bool(i % 2))


def page_achievements(pdf):
    pdf.add_page()

    pdf.section('Achievements')
    pdf.body(
        f"There are {len(ACHIEVEMENTS)} achievements split across four categories. "
        "Each achievement grants a permanent +1% bonus to all Steps and Hype production. "
        f"Unlock all {len(ACHIEVEMENTS)} for a stacked +{len(ACHIEVEMENTS)}% boost on top of everything else."
    )

    categories = [
        ('Step Milestones',      'total_steps', GN,  GL),
        ('Tap Milestones',       'taps',         OR,  OL),
        ('Companion Milestones', 'any_gen',      BL,  LL),
        ('Region Unlocks',       'region',       PU,  (235, 220, 248)),
    ]

    for cat_name, cond_type, hdr, row_tint in categories:
        group = [(i, a) for i, a in enumerate(ACHIEVEMENTS)
                 if a['cond']['type'] == cond_type]
        if not group:
            continue

        pdf.ln(3)
        pdf.subsection(f'{cat_name}  ({len(group)} achievements)', bg=hdr)

        ww = [10, 70, 78, 22]
        pdf.th(['#', 'Achievement Name', 'Unlock Condition', 'Reward'], ww, bg=hdr)
        for j, (idx, ach) in enumerate(group):
            pdf.tr([
                str(idx + 1),
                ach['name'],
                _ach_cond(ach['cond']),
                '+1% all',
            ], ww, aligns=['C', 'L', 'L', 'C'],
               alt=bool(j % 2), alt_color=row_tint)

        pdf.ln(2)


def page_regions(pdf):
    pdf.add_page()

    pdf.section('Trail Regions')
    pdf.body(
        "The world has four regions. Each unlocks automatically  -  for FREE  -  when your "
        "total step score reaches the threshold. The background scene and region label "
        "update instantly. Unlocking a region also fires a matching achievement."
    )

    descs = [
        'A peaceful woodland path lined with trees. The perfect starting point for your hiking journey. '
        'Tap away and build your first team.',
        'Gentle rolling hills and open skies. Your companions are pulling their weight '
        'and the steps are starting to add up on their own.',
        'Rugged terrain, thin air, and breathtaking views. Only a well-organised expedition '
        'makes it this far. Upgrade your team and keep pushing.',
        'The peak of it all. Reach this region and you have conquered the trail. '
        'This is what all those steps were for.',
    ]
    colors = [GN, GM, BL, (120, 60, 20)]

    for i, (region, desc, rc) in enumerate(zip(REGIONS, descs, colors)):
        y = pdf.get_y()
        H = 30

        pdf.set_fill_color(*rc)
        pdf.rect(15, y, 5, H, 'F')
        pdf.set_fill_color(*GR)
        pdf.rect(20, y, 175, H, 'F')

        pdf.set_font('Helvetica', 'B', 12)
        pdf.set_text_color(*rc)
        pdf.set_xy(24, y + 4)
        unlock = 'Start of game' if i == 0 else f'{format_number(region["unlock_steps"])} total steps'
        pdf.cell(0, 6, f'Region {i + 1}:  {region["name"]}',
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        pdf.set_font('Helvetica', 'I', 8.5)
        pdf.set_text_color(*G2)
        pdf.set_xy(24, pdf.get_y())
        pdf.cell(0, 5, f'Unlocks at: {unlock}',
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        pdf.set_font('Helvetica', '', 9)
        pdf.set_text_color(*BK)
        pdf.set_xy(24, pdf.get_y() + 1)
        pdf.multi_cell(167, 5, desc, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        pdf.set_y(y + H + 3)

    pdf.ln(2)

    # Progression arc
    pdf.section('Progression Arc  (approximate active-play times)')
    arc = [
        ('0 - 2 min',     'Tap to earn Hype. Buy your first Hiking Buddy.'),
        ('2 - 10 min',    'Stack Hiking Buddies. Buy Trail Snacks and Binoculars upgrades immediately.'),
        ('10 - 25 min',   'Trail Scouts and Nature Guides come online. Step income starts compounding.'),
        ('25 - 45 min',   'Park Rangers active. Better Shoes + Walking Poles tap upgrades in reach.'),
        ('45 - 60 min',   'Mountain Club unlocks. Approaching Rolling Hills region transition.'),
        ('60 - 80 min',   'Expedition Teams running. Trail Fever global multiplier (x1.5 all) available.'),
        ('80 - 100 min',  'Research Crew online. Mountain Pass region reached.'),
        ('100 - 120 min', 'Summit Legends + Mountain Madness multiplier. Push for The Summit!'),
    ]
    ww = [30, 150]
    pdf.th(['Time', 'What Happens'], ww, bg=GN)
    for j, (t, d) in enumerate(arc):
        pdf.tr([t, d], ww, aligns=['C', 'L'], alt=bool(j % 2))

    pdf.ln(5)
    pdf.rule()
    pdf.set_font('Helvetica', 'I', 9)
    pdf.set_text_color(*G2)
    pdf.cell(0, 6,
             'Hiker Idle Adventure   -   built with Python 3 + curses  |  guide generated with fpdf2',
             align='C', new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(*BK)


# ── Main ─────────────────────────────────────────────────────────────────────────

def main():
    pdf = GamePDF()
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.set_margins(15, 15, 15)

    page_cover(pdf)
    page_how_to_play(pdf)
    page_companions(pdf)
    page_upgrades(pdf)
    page_achievements(pdf)
    page_regions(pdf)

    out = 'hiker_idle_guide.pdf'
    pdf.output(out)
    print(f'Generated: {out}  ({pdf.page_no()} pages)')


if __name__ == '__main__':
    main()
