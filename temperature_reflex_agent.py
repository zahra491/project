# -*- coding: utf-8 -*-
"""
عامل ساده واکنشی (Simple Reflex Agent)
مسئله: کنترل دمای 2 خانه به سمت دمای هدف 20 درجه
دمای اولیه: خانه 1 = 17 درجه ، خانه 2 = 24 درجه
"""

import sys

# ---------- پارامترهای عامل و محیط ----------
TARGET_TEMP = 20.0      # دمای هدف (هر دو خانه)
TOLERANCE = 0.5         # حد مجاز خطا (بازه هدف: 19.5 تا 20.5)
HEATER_STEP = 1.0       # تاثیر هیتر در هر گام: +1 درجه
COOLER_STEP = 1.0       # تاثیر کولر در هر گام: -1 درجه
MAX_STEPS = 20          # حداکثر تعداد گام های حلقه کنترل

try:
    sys.stdout.reconfigure(encoding="utf-8")  # نمایش درست فارسی در ویندوز
except Exception:
    pass


# ---------- قواعد شرط-عمل عامل ساده واکنشی ----------
def simple_reflex_action(temp, target=TARGET_TEMP, tolerance=TOLERANCE):
    """
    فقط با درك لحظه اي دما (بدون حافظه) يكي از سه عمل را برمي گرداند:
      - كمتر از هدف  -> HEATER (گرمایش)
      - بیشتر از هدف -> COOLER (سرمایش)
      - داخل بازه هدف -> OFF    (خاموش)
    """
    if temp < target - tolerance:
        return "HEATER"
    elif temp > target + tolerance:
        return "COOLER"
    else:
        return "OFF"


# ---------- مدل ساده محیط (تغییر دما پس از اعمال عمل) ----------
def environment_step(rooms, actions):
    """دمای هر خانه را بر اساس عمل انتخابی تغییر مي دهد."""
    new_rooms = {}
    for name, temp in rooms.items():
        action = actions[name]
        if action == "HEATER":
            new_rooms[name] = round(temp + HEATER_STEP, 2)
        elif action == "COOLER":
            new_rooms[name] = round(temp - COOLER_STEP, 2)
        else:
            new_rooms[name] = temp
    return new_rooms


# ---------- اجرای حلقه کنترل ----------
def run_agent():
    # وضعیت اولیه محیط
    rooms = {"خانه 1": 17.0, "خانه 2": 24.0}

    print("=" * 68)
    print("عامل ساده واکنشی - کنترل دمای 2 خانه به سمت 20 درجه")
    print("=" * 68)
    print(f"{'گام':>4} | {'دمای خانه 1':>12} | {'عمل 1':>8} | "
          f"{'دمای خانه 2':>12} | {'عمل 2':>8}")
    print("-" * 68)

    for step in range(MAX_STEPS + 1):
        # --- 1) درک (Perception) : خواندن دمای لحظه اي هر خانه ---
        # --- 2) قواعد شرط-عمل (Condition -> Action) ---
        actions = {name: simple_reflex_action(temp)
                   for name, temp in rooms.items()}

        # نمایش وضعیت این گام
        a1, a2 = actions["خانه 1"], actions["خانه 2"]
        print(f"{step:>4} | {rooms['خانه 1']:>12} | {a1:>8} | "
              f"{rooms['خانه 2']:>12} | {a2:>8}")

        # --- 3) شرط توقف : هر دو خانه به بازه هدف رسيده اند ---
        in_target = all(abs(t - TARGET_TEMP) <= TOLERANCE
                        for t in rooms.values())
        if in_target:
            print("-" * 68)
            print(">> هر دو خانه به دمای هدف رسیدند. عامل متوقف شد.")
            break

        # --- 4) اعمال عمل روی محیط و دریافت وضعیت جديد ---
        rooms = environment_step(rooms, actions)
    else:
        print("-" * 68)
        print(">> تعداد گام ها به سقف رسید (عدم همگرایی).")

    print("=" * 68)
    print(f"دمای نهایی: خانه 1 = {rooms['خانه 1']} | "
          f"خانه 2 = {rooms['خانه 2']} | هدف = {TARGET_TEMP}")
    print("=" * 68)


if __name__ == "__main__":
    run_agent()
