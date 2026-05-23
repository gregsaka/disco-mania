import time
import random
from data import GENERATORS, UPGRADES, ACHIEVEMENTS, REGIONS, EVENTS


class Game:
    def __init__(self):
        self.steps = 0.0
        self.total_steps = 0.0
        self.tap_count = 0
        self.tap_power = 1.0

        self.gen_owned = [0] * len(GENERATORS)
        self.gen_mult  = [1.0] * len(GENERATORS)

        self.upg_purchased = [False] * len(UPGRADES)

        self.ach_unlocked = [False] * len(ACHIEVEMENTS)
        self.ach_bonus = 1.0  # starts at 1.0, +0.01 per achievement

        self.hype = 0.0          # spendable currency (spent on companions & gear)

        self.global_mult = 1.0
        self.steps_per_sec = 0.0
        self.region = 0

        self.game_elapsed = 0.0
        self.speed = 1
        self.active_event   = None  # (event_dict, expiry_game_elapsed) or None
        self.event_cooldown = 60.0  # game-seconds until first event

        # UI state
        self.notifications = []   # list of (message, expiry_float)
        self.tap_popup = None     # (text, expiry_float) or None
        self.show_achievements = False
        self.upg_mode = False     # waiting for digit after pressing 'u'

    # ------------------------------------------------------------------ actions

    def tap(self):
        earned = self.tap_power * self.ach_bonus
        self.steps += earned
        self.total_steps += earned
        self.hype += earned
        self.tap_count += 1
        self.tap_popup = (f"+{self._fmt(earned)} steps & hype", time.time() + 1.0)
        self._post_update()
        return earned

    def buy_generator(self, index):
        if not (0 <= index < len(GENERATORS)):
            return False
        cost = self.gen_cost(index)
        if self.hype < cost:
            return False
        self.hype -= cost
        self.gen_owned[index] += 1
        self._post_update()
        return True

    def buy_upgrade(self, index):
        if not (0 <= index < len(UPGRADES)):
            return False
        if self.upg_purchased[index]:
            return False
        if not self.upg_available(index):
            return False
        upg = UPGRADES[index]
        if self.hype < upg['cost']:
            return False
        self.hype -= upg['cost']
        self.upg_purchased[index] = True
        self._apply_upgrade(index)
        self._post_update()
        return True

    # -------------------------------------------------------------- game loop

    def tick(self, dt):
        self.game_elapsed += dt

        if self.active_event:
            ev, expiry = self.active_event
            if self.game_elapsed >= expiry:
                self._end_event(ev)
                self.active_event = None

        self.event_cooldown -= dt
        if self.event_cooldown <= 0 and not self.active_event:
            self._fire_event()

        earned = self.steps_per_sec * dt
        self.steps += earned
        self.total_steps += earned
        self.hype += earned
        self._check_regions()
        self._check_achievements()

    # ------------------------------------------------------------ computations

    def gen_cost(self, index):
        return GENERATORS[index]['base_cost'] * (1.10 ** self.gen_owned[index])

    def gen_production(self, index):
        return (GENERATORS[index]['base_prod']
                * self.gen_owned[index]
                * self.gen_mult[index])

    def upg_available(self, index):
        if self.upg_purchased[index]:
            return False
        cond = UPGRADES[index]['unlock']
        t = cond['type']
        if t == 'gen_owned':
            return self.gen_owned[cond['gen']] >= cond['amount']
        if t == 'taps':
            return self.tap_count >= cond['amount']
        if t == 'total_steps':
            return self.total_steps >= cond['amount']
        return False

    def available_upgrades(self):
        return [(i, UPGRADES[i]) for i in range(len(UPGRADES))
                if not self.upg_purchased[i] and self.upg_available(i)]

    def ach_count(self):
        return sum(self.ach_unlocked)

    # ---------------------------------------------------------- internal helpers

    def _post_update(self):
        self._recompute()
        self._check_regions()
        self._check_achievements()

    def _recompute(self):
        total = sum(
            GENERATORS[i]['base_prod'] * self.gen_owned[i] * self.gen_mult[i]
            for i in range(len(GENERATORS))
        )
        self.steps_per_sec = total * self.global_mult * self.ach_bonus

    def _apply_upgrade(self, index):
        eff = UPGRADES[index]['effect']
        t = eff['type']
        if t == 'gen_mult':
            self.gen_mult[eff['gen']] *= eff['mult']
        elif t == 'tap_mult':
            self.tap_power *= eff['mult']
        elif t == 'global_mult':
            self.global_mult *= eff['mult']

    def _check_regions(self):
        for i in range(len(REGIONS) - 1, -1, -1):
            if self.total_steps >= REGIONS[i]['unlock_steps'] and i > self.region:
                self.region = i
                self.notifications.append((
                    f"  New region unlocked: {REGIONS[i]['name']}!  ",
                    time.time() + 5.0
                ))
                break

    def _check_achievements(self):
        for i, ach in enumerate(ACHIEVEMENTS):
            if not self.ach_unlocked[i] and self._eval_ach(ach):
                self.ach_unlocked[i] = True
                self.ach_bonus += 0.01
                self.notifications.append((
                    f"  Achievement: {ach['name']}! (+1% steps)  ",
                    time.time() + 4.0
                ))
                self._recompute()

    def _eval_ach(self, ach):
        cond = ach['cond']
        t = cond['type']
        if t == 'total_steps':
            return self.total_steps >= cond['amount']
        if t == 'taps':
            return self.tap_count >= cond['amount']
        if t == 'any_gen':
            return any(o >= cond['amount'] for o in self.gen_owned)
        if t == 'region':
            return self.region >= cond['index']
        return False

    def _fire_event(self):
        ev = random.choice(EVENTS)
        self._apply_event(ev)
        if 'duration' in ev:
            self.active_event = (ev, self.game_elapsed + ev['duration'])
        self.notifications.append((ev['msg'], time.time() + 5.0))
        self.event_cooldown = random.uniform(45, 90)

    def _apply_event(self, ev):
        t = ev['type']
        if t == 'temp_global':
            self.global_mult *= ev['mult']
            self._recompute()
        elif t == 'temp_tap':
            self.tap_power *= ev['mult']
        elif t == 'instant_prod':
            delta = self.steps_per_sec * ev['secs']
            self.hype  = max(0, self.hype  + delta)
            self.steps = max(0, self.steps + delta)
            if delta > 0:
                self.total_steps += delta

    def _end_event(self, ev):
        t = ev['type']
        if t == 'temp_global':
            self.global_mult /= ev['mult']
            self._recompute()
        elif t == 'temp_tap':
            self.tap_power /= ev['mult']

    def elapsed_str(self):
        secs = int(self.game_elapsed)
        h, rem = divmod(secs, 3600)
        m, s = divmod(rem, 60)
        return f"{h:02d}:{m:02d}:{s:02d}"

    def clean_notifications(self):
        now = time.time()
        self.notifications = [(m, e) for m, e in self.notifications if e > now]

    def _fmt(self, n):
        from utils import format_number
        return format_number(n)
