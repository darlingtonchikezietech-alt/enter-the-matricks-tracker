#!/usr/bin/env python3
"""
Balance simulator for Enter The Matricks (bible section 5 + bosses, incl. P-34 and P-35).

Deterministic, stdlib-only. Mirrors the heat rules that UCannonComponent
must implement, so design numbers and code can be checked against each other.

Usage:
    python3 tools/balance_sim.py            # print report
    python3 tools/balance_sim.py --check    # exit 1 if any design assertion fails (used in CI)
"""
import argparse
import math
import sys

DT = 0.001  # 1 ms simulation step

# ---- Tuning (keep in sync with Content/ETM/Data and docs/PRODUCT_BIBLE.md §5) ----
FIRE_RATE = 10.0          # shots/s per cannon (P-34)
DAMAGE = 25.0             # (P-34)
WEAK_MULT = 2.0
HEAT_CAP = 100.0
HEAT_PER_SHOT = 1.0       # (P-34) about 100 shots from cold to overheat
PASSIVE_COOL = 18.0       # /s
PASSIVE_DELAY = 0.4       # s since last shot
VENT_COOL = 40.0          # /s, replaces passive while venting (not additive)
OVERHEAT_UNLOCK = 35.0
VENT_DURING_LOCK = False  # v1.1 patch P-01: overheat lock = passive cooling only

# Missile pods (P-35)
PODS = 2
POD_CAPACITY = 5
MISSILE_RELOAD = 4.0        # s after the last shot until the whole pod is back
MISSILE_EMPTY_RELOAD = 5.0  # the same once the pod has been run empty
MISSILE_FIRE_GAP = 0.25     # s between button presses. An assumption: the game sets no limit of its own
MISSILE_DIRECT = 300.0    # x WEAK_MULT on a weak point
MISSILE_SPLASH = 120.0    # linear falloff to zero at MISSILE_SPLASH_RADIUS
MISSILE_SPLASH_RADIUS = 3.0  # m


class Cannon:
    def __init__(self):
        self.heat = 0.0
        self.locked = False
        self.since_shot = 99.0
        self.cooldown = 0.0
        self.shots = 0

    def step(self, trigger: bool, vent: bool):
        """Advance one DT. Returns True if a shot fired this step."""
        fired = False
        self.cooldown = max(0.0, self.cooldown - DT)
        self.since_shot += DT
        if vent and self.locked and not VENT_DURING_LOCK:
            vent = False
        if vent:
            self.heat = max(0.0, self.heat - VENT_COOL * DT)
        elif self.since_shot >= PASSIVE_DELAY:
            self.heat = max(0.0, self.heat - PASSIVE_COOL * DT)
        if self.locked and self.heat <= OVERHEAT_UNLOCK:
            self.locked = False
        # Venting blocks firing on that cannon (bible §5)
        if trigger and not vent and not self.locked and self.cooldown <= 0.0:
            self.heat += HEAT_PER_SHOT
            self.shots += 1
            self.since_shot = 0.0
            self.cooldown = 1.0 / FIRE_RATE
            fired = True
            if self.heat >= HEAT_CAP:
                self.heat = HEAT_CAP
                self.locked = True
        return fired


def time_to_overheat():
    c = Cannon()
    t = 0.0
    while not c.locked:
        c.step(True, False)
        t += DT
    return t, c.shots


def recovery_time(vent: bool):
    c = Cannon()
    c.heat, c.locked, c.since_shot = HEAT_CAP, True, 0.0
    t = 0.0
    while c.locked:
        c.step(False, vent)
        t += DT
    return t


def sustained_dps(policy: str, seconds=60.0, mult=1.0):
    """policy: 'hold' (trigger held, passive only), 'hold_vent' (vent when locked),
    'burst_vent' (fire until heat>=81 then vent to 0)."""
    c = Cannon()
    venting = False
    t = 0.0
    while t < seconds:
        if policy == "hold":
            c.step(True, False)
        elif policy == "hold_vent":
            c.step(not c.locked, c.locked)
        elif policy == "burst_vent":
            if not venting and c.heat >= HEAT_CAP - HEAT_PER_SHOT * 2:
                venting = True
            if venting and c.heat <= 0.0:
                venting = False
            c.step(not venting, venting)
        t += DT
    return c.shots * DAMAGE * mult / seconds


def window_damage(window_s, cannons=2, accuracy=0.7, mult=WEAK_MULT, start_heat=0.0):
    """Max damage both cannons deal to a weak point in one exposure window."""
    total = 0.0
    for _ in range(cannons):
        c = Cannon()
        c.heat = start_heat
        t = 0.0
        while t < window_s:
            c.step(True, False)
            t += DT
        total += c.shots * DAMAGE * mult * accuracy
    return total


class Pod:
    """One arm's pod; mirrors ETMMissile::FPod in the game. The whole pod returns at once; a shot restarts the wait."""
    def __init__(self):
        self.count = POD_CAPACITY
        self.timer = 0.0
        self.since_shot = 99.0

    def step(self, dt):
        self.since_shot += dt
        if self.count >= POD_CAPACITY:
            self.timer = 0.0
            return
        self.timer += dt
        if self.timer >= (MISSILE_EMPTY_RELOAD if self.count <= 0 else MISSILE_RELOAD) - 1e-9:
            self.count = POD_CAPACITY
            self.timer = 0.0

    def fire(self):
        if self.count <= 0 or self.since_shot < MISSILE_FIRE_GAP - 1e-9:
            return 0
        self.count -= 1
        self.timer = 0.0
        self.since_shot = 0.0
        return 1


def missiles_in(seconds, dt=0.01):
    """Missiles both pods fire in this time, starting full and firing as fast as the button allows."""
    pods, fired = [Pod() for _ in range(PODS)], 0
    for _ in range(round(seconds / dt)):
        for p in pods:
            fired += p.fire()
            p.step(dt)
    return fired


def exposures_to_kill(core_hp, window_s, accuracy=0.7, missiles=True, missile_accuracy=None, direct=None):
    """
    Whole core openings needed, and the core HP left after the first one.
    Strongest player case: pods full and cannons cold at every opening (openings are further apart than a reload),
    firing without a pause, and every missile fired lands before the core shuts.
    missile_accuracy defaults to the cannons' accuracy; direct overrides the missile's damage, to try a value.
    """
    missile_accuracy = accuracy if missile_accuracy is None else missile_accuracy
    direct = MISSILE_DIRECT if direct is None else direct
    per_opening = window_damage(window_s, accuracy=accuracy)
    if missiles:
        per_opening += missiles_in(window_s) * direct * WEAK_MULT * missile_accuracy
    return math.ceil(core_hp / per_opening - 1e-9), core_hp - per_opening


def splash_kill_radius(hp):
    """Distance in metres within which splash alone kills an enemy with hp; 0 if it never does."""
    return max(0.0, MISSILE_SPLASH_RADIUS * (1.0 - hp / MISSILE_SPLASH))


def report():
    lines, failures = [], []

    def check(cond, msg):
        (lines if cond else failures).append(("OK   " if cond else "FAIL ") + msg)

    t_oh, shots_oh = time_to_overheat()
    rec_passive = recovery_time(False)
    rec_vent = recovery_time(True)
    lines.append(f"Time to overheat from cold: {t_oh:.2f}s ({shots_oh} shots, {shots_oh*DAMAGE:.0f} dmg)")
    lines.append(f"Overheat recovery (passive): {rec_passive:.2f}s | (venting): {rec_vent:.2f}s")
    check(9.0 <= t_oh <= 11.0 and 95 <= shots_oh <= 105, "P-34: cold cannon overheats after ~100 shots / ~10 s of continuous fire")

    d_hold = sustained_dps("hold")
    d_hold_vent = sustained_dps("hold_vent")
    d_burst = sustained_dps("burst_vent")
    lines.append(f"Sustained DPS/cannon: hold={d_hold:.1f}  hold+vent-on-lock={d_hold_vent:.1f}  burst+vent={d_burst:.1f}")
    lines.append(f"Theoretical both-cannon peak {2*FIRE_RATE*DAMAGE:.0f} dps vs sustained both-cannon (burst+vent): {2*d_burst:.0f} dps")
    check(d_burst > d_hold, "Bible: alternating bursts + venting outperforms holding the trigger")
    check(d_burst > d_hold_vent * 1.2, "P-01: skilled burst+vent beats 'hold until lock then vent' by >20%")

    # Enemy shots-to-kill (body hits unless noted)
    enemies = {"Shardling": 80, "Needle Drone": 120, "Siphon": 200, "Cradle Bomber": 160,
               "Lance Walker": 320, "Bulwark (body after node)": 480}
    for name, hp in enemies.items():
        n = -(-hp // DAMAGE)
        lines.append(f"  {name:<26} {hp:>4} HP -> {int(n)} body shots ({n/FIRE_RATE:.2f}s one cannon)")
    check(-(-120 // DAMAGE) / FIRE_RATE < 1.5, "Needle Drone killable by one cannon inside its 1.5s telegraph")

    # Bosses (v1.1: all designated boss targets are weak points, x2)
    acc = 0.7
    gb_window = window_damage(4.0, accuracy=acc)
    gb_core = 6500  # P-34
    lines.append(f"Gatebreaker: 4s core window @70% acc both cannons = {gb_window:.0f} dmg -> "
                 f"{gb_core/gb_window:.1f} windows for {gb_core} HP core")
    check(2 <= gb_core / gb_window <= 4, "Gatebreaker core needs 2-4 exposures (not a sponge, not a one-shot)")

    cd_window = window_damage(5.0, accuracy=acc)
    cd_core = 8000  # P-34
    lines.append(f"Conductor: 5s core window @70% acc = {cd_window:.0f} dmg -> "
                 f"{cd_core/cd_window:.1f} windows for {cd_core} HP core (3 node sets = 3 guaranteed windows)")
    check(cd_core / cd_window <= 3.0, "Conductor core killable within its 3 guaranteed node-set exposures at 70% acc")
    cd_window_50 = window_damage(5.0, accuracy=0.5)
    lines.append(f"Conductor at 50% acc: {cd_core/cd_window_50:.1f} windows -> fallback interrupt-reopen required "
                 f"({'YES' if cd_core/cd_window_50 > 3 else 'no'})")

    node_shots = -(-240 // (DAMAGE * WEAK_MULT))
    lines.append(f"Conductor node 240 HP = {int(node_shots)} weak-point shots; 6s pairing window (10s assisted)")

    # Missile pods (P-35, retuned by the owner in the headset: T-0073, T-0076)
    def note(cond, msg):
        """A design goal the owner's retuning gave up. Shown, not failed: whether to restore it is the owner's call."""
        lines.append(("OK   " if cond else "NOTE ") + msg)

    volley = PODS * POD_CAPACITY
    sustained = missiles_in(60.0) * MISSILE_DIRECT / 60.0
    lines.append(f"Missiles: full volley ({volley}) on a weak point @70% acc = {volley * MISSILE_DIRECT * WEAK_MULT * acc:.0f} dmg; "
                 f"sustained {sustained:.0f} dps on a body against {2 * d_burst:.0f} for both cannons")
    bosses = (("Gatebreaker, furnace fired (4 s)", gb_core, 4.0), ("Gatebreaker, interrupted (6 s)", gb_core, 6.0),
              ("Conductor (5 s)", cd_core, 5.0))
    for name, core, window in bosses:
        base, _ = exposures_to_kill(core, window, missiles=False)
        n, left = exposures_to_kill(core, window)
        homing, _ = exposures_to_kill(core, window, missile_accuracy=1.0)
        lines.append(f"  {name:<33} {base} -> {n} opening(s) with missiles ({max(0, left):.0f} of {core} HP left after the first; "
                     f"{homing} if every homing missile hits)")
        check(2 <= base <= 3, f"P-34: {name} core takes 2-3 openings with cannons alone at 70% acc")
        note(2 <= n <= 3, f"P-35: {name} core takes 2-3 openings with missiles at 70% acc")
    note(sustained < d_burst, "P-35: missiles stay secondary (sustained dps under half the cannons')")

    # What would bring the goals back, one change at a time.
    def goals_met(direct, scale=1.0):
        return all(2 <= exposures_to_kill(core * scale, window, direct=direct)[0] <= 3 for _, core, window in bosses)
    damage = next((d for d in range(int(MISSILE_DIRECT), 0, -10) if goals_met(d)), None)
    health = next((k / 100 for k in range(100, 401, 5) if goals_met(MISSILE_DIRECT, k / 100)), None)
    lines.append(f"  To bring back 2-3 openings @70% acc: direct damage {damage} or less"
                 + (f", or boss cores at {health:.2f}x health" if health else ", or no single health change does it"))
    for name, hp in enemies.items():
        r = splash_kill_radius(hp)
        lines.append(f"  {name:<26} {math.ceil(hp / MISSILE_DIRECT)} missile(s) direct; "
                     + (f"splash kills within {r:.1f} m" if r > 0 else "splash alone does not kill"))

    # Population audit (bible v1.0 claimed 60 non-boss in L1)
    l1 = [8, 6 + 8, 2 + 6 + 2, 3 + 4 + 4, 6 + 2]
    l2 = [6 + 8, 4 + 2 + 4, 3 + 6 + 2, 4]
    lines.append(f"Level 1 non-boss population from storyboard: {sum(l1)} (v1.0 text said 60)")
    lines.append(f"Level 2 pre-boss population from storyboard: {sum(l2)} (v1.0 text said 39)")
    check(sum(l1) == 51, "Level 1 population matches v1.1 text (51)")
    check(sum(l2) == 39, "Level 2 population matches v1.1 text (39)")
    return lines, failures


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    lines, failures = report()
    print("\n".join(lines))
    if failures:
        print("\n".join(failures))
    if args.check and failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
