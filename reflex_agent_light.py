# -*- coding: utf-8 -*-
"""عامل واکنشی ساده برای مسئله سوئیچ نور در محیط 2x2."""

import random
import sys

# سازگاری با کنسول‌های ویندوز (cp1252) برای چاپ متن فارسی
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# ------------------------------------------------------------------
# محیط (Environment)
# ------------------------------------------------------------------
class LightEnvironment:
    """محیط 2x2 با چراغ روشن/خاموش در هر خانه."""

    def __init__(self, initial_state=None, seed=None):
        self.rng = random.Random(seed)
        # حالت اولیه: 4 مقدار بولین به ترتیب (0,0), (0,1), (1,0), (1,1)
        if initial_state is None:
            initial_state = [self.rng.choice([True, False]) for _ in range(4)]
        self.lights = list(initial_state)

    def perceive(self):
        """بازگرداندن مشاهده: وضعیت فعلی چهار چراغ."""
        return tuple(self.lights)

    def apply(self, action):
        """اعمال عمل: ('toggle', i) یا ('noop', None)."""
        kind, index = action
        if kind == "toggle":
            self.lights[index] = not self.lights[index]

    def is_goal_reached(self):
        """هدف: همه چراغ‌ها روشن باشند."""
        return all(self.lights)

    def render(self):
        rows = []
        for r in range(2):
            row = " | ".join("ON " if self.lights[r * 2 + c] else "OFF" for c in range(2))
            rows.append(row)
        return "\n---+---\n".join(rows)


# ------------------------------------------------------------------
# عامل واکنشی ساده (Simple Reflex Agent)
# ------------------------------------------------------------------
class SimpleReflexLightAgent:
    """
    قواعد شرطی-عملیف:
      - اگر چراغ خاموش باشد -> روشن کن (اولین مورد مناسب)
      - اگر همه روشن باشند  -> هیچ کاری نکن
    حافظه ندارد: تصمیم فقط بر اساس مشاهده لحظه‌ای.
    """

    def decide(self, percept):
        for i, is_on in enumerate(percept):
            if not is_on:                 # شرط: خاموش
                return ("toggle", i)      # عمل: روشن کن
        return ("noop", None)             # شرط: همه روشن -> بی‌کاری

    def name(self):
        return "SimpleReflexAgent"


# ------------------------------------------------------------------
# حلقه شبیه‌سازی
# ------------------------------------------------------------------
def run_simulation(env, agent, max_steps=12, verbose=True):
    steps = 0
    if verbose:
        print("حالت اولیه محیط:")
        print(env.render(), "\n")

    while not env.is_goal_reached() and steps < max_steps:
        percept = env.perceive()          # 1) شناخت
        action = agent.decide(percept)    # 2 و 3) تطبیق + انتخاب
        env.apply(action)                 # 4) اجرا
        steps += 1                        # 5) تکرار

        if verbose:
            desc = "روشن کردن خانه شماره %d" % action[1] if action[0] == "toggle" else "هیچ"
            print(f"گام {steps}: مشاهده={percept} -> عمل={desc}")
            print(env.render(), "\n")

    goal = env.is_goal_reached()
    if verbose:
        print("نتیجه:", "هدف محقق شد ✔" if goal else "به سقف تعداد گام رسید (هدف برآورده نشد) ✘")
    return goal, steps


if __name__ == "__main__":
    # محیط با حالت اولیه مشخص برای نمایش قطعی
    env = LightEnvironment(initial_state=[False, True, False, False])
    agent = SimpleReflexLightAgent()
    run_simulation(env, agent, max_steps=8)
