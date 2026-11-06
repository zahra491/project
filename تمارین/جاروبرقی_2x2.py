# -*- coding: utf-8 -*-
"""
عامل جاروبرقی در محیط 2 در 2 (Vacuum World)

محیط: یک شبکه 2x2 که هر خانه می‌تواند کثیف (dirty) یا تمیز (clean) باشد.
عامل: یک جاروبرقی که فقط 4 عمل دارد:
    UP (بالا) - DOWN (پایین) - LEFT (چپ) - RIGHT (راست)
    و عمل SUCK (مکیدن/جارو کردن) برای تمیز کردن خانه کثیف.

هر خانه یک مختصات (row, col) دارد:
    (0,0) (0,1)
    (1,0) (1,1)
"""

import random


# ---------------------------------------------------------------------------
# 1) کلاس محیط (Environment)
# ---------------------------------------------------------------------------
class VacuumEnvironment:
    """محیط 2x2 جاروبرقی: وضعیت خانه‌ها و موقعیت عامل."""

    def __init__(self, dirty_cells=None):
        # موقعیت اولیه عامل: ردیف 0، ستون 0
        self.agent_pos = (0, 0)

        # وضعیت خانه‌ها: True یعنی کثیف است
        # اگر خانه‌ای مشخص نشود، به‌صورت تصادفی کثیف می‌شود
        if dirty_cells is None:
            dirty_cells = [(r, c)
                           for r in range(2) for c in range(2)
                           if random.random() < 0.5]

        self.state = {(r, c): False for r in range(2) for c in range(2)}
        for cell in dirty_cells:
            self.state[cell] = True

        self.score = 0      # امتیاز: هر خانه تمیز +1
        self.steps = 0      # شمارنده حرکت‌ها

    # ------------------------------------------------------------------ #
    def is_dirty(self, cell=None):
        """آیا خانه داده‌شده (یا خانه فعلی عامل) کثیف است؟"""
        if cell is None:
            cell = self.agent_pos
        return self.state[cell]

    # ------------------------------------------------------------------ #
    def perceive(self):
        """سنسورها: عامل موقعیت فعلی و وضعیت کثیفی آن را می‌بیند."""
        return {
            "location": self.agent_pos,
            "dirty": self.is_dirty(),
        }

    # ------------------------------------------------------------------ #
    def execute(self, action):
        """
        اجرای عمل عامل در محیط و برگرداندن پاداش (reward).
        عملکرد محیط (percept + action) -> (state جدید، reward)
        """
        self.steps += 1
        r, c = self.agent_pos

        if action == "SUCK":
            # اگر کثیف بود، تمیزش کن و پاداش بگیر
            if self.state[self.agent_pos]:
                self.state[self.agent_pos] = False
                self.score += 1
                return +10          # پاداش مثبت
            return 0                 # قبلاً تمیز بود → بدون پاداش

        # حرکت‌ها (مرزها را رعایت کن)
        moves = {
            "UP":    (-1, 0),
            "DOWN":  (+1, 0),
            "LEFT":  (0, -1),
            "RIGHT": (0, +1),
        }
        if action in moves:
            dr, dc = moves[action]
            nr, nc = r + dr, c + dc
            if 0 <= nr < 2 and 0 <= nc < 2:
                self.agent_pos = (nr, nc)
                return -1           # هزینه کوچک هر حرکت
            return -5               # برخورد با دیوار → جریمه

        return 0

    # ------------------------------------------------------------------ #
    def all_clean(self):
        """آیا همه خانه‌ها تمیز شده‌اند؟"""
        return not any(self.state.values())

    # ------------------------------------------------------------------ #
    def __str__(self):
        نمایش = ""
        for r in range(2):
            for c in range(2):
                نمایش += "💀" if self.state[(r, c)] else "✨"
                if (r, c) == self.agent_pos:
                    نمایش += "🤖"
                نمایش += "  "
            نمایش += "\n"
        return نمایش


# ---------------------------------------------------------------------------
# 2) کلاس عامل (Agent) — عامل بازتابی ساده (Simple Reflex Agent)
# ---------------------------------------------------------------------------
class SimpleReflexVacuumAgent:
    """
    قاعده عامل (Rule-based):
      - اگر خانه کثیف است  → SUCK
      - وگرنه در جهت اولویت حرکت کن تا خانه کثیف بعدی را پیدا کنی.

    این عامل حافظه ندارد؛ فقط به ادراک فعلی واکنش نشان می‌دهد.
    """

    # ترتیب حرکت برای پوشش کامل شبکه 2x2
    STRATEGY = ["RIGHT", "DOWN", "LEFT", "UP"]

    def act(self, percept):
        if percept["dirty"]:
            return "SUCK"
        # اگر تمیز است، یکی از حرکت‌های استراتژیک را امتحان کن
        return random.choice(self.STRATEGY)


# ---------------------------------------------------------------------------
# 3) عامل با حافظه (Model-based) — برای مقایسه
# ---------------------------------------------------------------------------
class ModelBasedVacuumAgent:
    """با حافظه: خانه‌های تمیزشده را به‌خاطر می‌سپارد."""

    def __init__(self):
        self.visited = set()

    def act(self, percept):
        loc, dirty = percept["location"], percept["dirty"]
        self.visited.add(loc)

        if dirty:
            return "SUCK"

        # اگر همه خانه‌های 2x2 دیده شدند و همه تمیزند، بایست
        if len(self.visited) == 4:
            return "IDLE"

        # حرکت به سمت خانه‌ای که هنوز دیده نشده
        for r in range(2):
            for c in range(2):
                if (r, c) not in self.visited:
                    if c > loc[1]:
                        return "RIGHT"
                    if c < loc[1]:
                        return "LEFT"
                    if r > loc[0]:
                        return "DOWN"
                    return "UP"
        return "IDLE"


# ---------------------------------------------------------------------------
# 4) حلقه اجرا (Run)
# ---------------------------------------------------------------------------
def run(agent, max_steps=40, dirty=None, verbose=True):
    env = VacuumEnvironment(dirty_cells=dirty)

    if verbose:
        print("وضعیت اولیه محیط (🤖 = عامل، 💀 = کثیف، ✨ = تمیز):")
        print(env)

    done = False
    while not done and env.steps < max_steps:
        percept = env.perceive()                 # ادراک
        action = agent.act(percept)              # تصمیم عامل

        if action == "IDLE":
            if verbose:
                print("عامل متوقف شد: همه خانه‌ها تمیز است.")
            break

        reward = env.execute(action)             # اجرای عمل
        if verbose:
            print(f"گام {env.steps:>2}: مکان={percept['location']} | "
                  f"کثیف={percept['dirty']} | عمل={action} | "
                  f"پاداش={reward}")

        done = env.all_clean()

    if verbose:
        print("\nوضعیت نهایی:")
        print(env)
        print(f"امتیاز نهایی: {env.score} | تعداد گام‌ها: {env.steps}")
        if env.all_clean():
            print("✅ محیط کاملاً تمیز شد!")
        else:
            print("⚠️  هنوز خانه کثیف باقی مانده (به سقف گام‌ها رسید).")

    return env.score, env.steps, env.all_clean()


# ---------------------------------------------------------------------------
# 5) اجرای برنامه
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 55)
    print("  عامل بازتابی ساده (Simple Reflex Agent)")
    print("=" * 55)
    run(SimpleReflexVacuumAgent(), max_steps=30)

    print("\n" + "=" * 55)
    print("  عامل مدلی با حافظه (Model-Based Agent)")
    print("=" * 55)
    run(ModelBasedVacuumAgent(), max_steps=30)

    # آزمایش تکراری برای دیدن عملکرد میانگین
    print("\n" + "=" * 55)
    print("  میانگین عملکرد در 1000 اجرای تصادفی")
    print("=" * 55)
    for name, factory in [
        ("ساده  ", lambda: SimpleReflexVacuumAgent()),
        ("مدلی ", lambda: ModelBasedVacuumAgent()),
    ]:
        نتایج = [run(factory(), max_steps=30, verbose=False)
                 for _ in range(1000)]
        میانگین_امتیاز = sum(r[0] for r in نتایج) / len(نتایج)
        موفقیت = sum(1 for r in نتایج if r[2]) / len(نتایج) * 100
        print(f"عامل {name}: میانگین امتیاز={میانگین_امتیاز:5.2f} | "
              f"نرخ موفقیت={موفقیت:5.1f}%")
