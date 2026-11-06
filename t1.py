import random

# جهت‌ها: 0=راست، 1=پایین، 2=چپ، 3=بالا
DIRECTIONS = [(0, 1), (1, 0), (0, -1), (-1, 0)]
CELL_NAMES = {(0, 0): "A", (0, 1): "B", (1, 0): "C", (1, 1): "D"}


class VacuumEnvironment:
    """محیط 2x2 مسئله جاروبرقی"""

    def __init__(self, dirty_cells, start=(0, 0)):
        self.size = 2
        self.dirt = set(dirty_cells)   # مجموعه خانه‌های کثیف
        self.agent_pos = start         # موقعیت عامل (row, col)
        self.agent_dir = 0             # جهت فعلی عامل (0=راست)
        self.bump = False              # آیا حرکت قبلی به دیوار خورد؟

    def is_dirty(self):
        return self.agent_pos in self.dirt

    def sense(self):
        """ادراک فعلی عامل"""
        return {"dirty": self.is_dirty(), "bump": self.bump}

    def execute(self, action):
        """اجرای عمل روی محیط"""
        self.bump = False
        if action == "suck":
            self.dirt.discard(self.agent_pos)      # خانه تمیز می‌شود
        elif action == "turn_right":
            self.agent_dir = (self.agent_dir + 1) % 4
        elif action == "move":
            dr, dc = DIRECTIONS[self.agent_dir]
            nr, nc = self.agent_pos[0] + dr, self.agent_pos[1] + dc
            if 0 <= nr < self.size and 0 <= nc < self.size:
                self.agent_pos = (nr, nc)
            else:
                self.bump = True                   # برخورد با دیوار

    def render(self):
        lines = []
        for r in range(self.size):
            row = []
            for c in range(self.size):
                pos = (r, c)
                dirty = "*" if pos in self.dirt else "_"
                me = "@" if pos == self.agent_pos else " "
                row.append(f"{dirty}{me}")
            lines.append(" ".join(row))
        return "\n".join(lines)


class SimpleReflexAgent:
    """عامل واکنش ساده: تصمیم فقط بر اساس ادراک فعلی"""

    def act(self, percept):
        if percept["dirty"]:          # R1
            return "suck"
        if percept["bump"]:           # R2
            return "turn_right"
        return "move"                 # R3


def run(env, max_steps=30):
    agent = SimpleReflexAgent()
    print("وضعیت اولیه (* = کثیف، @ = عامل):")
    print(env.render())
    print("-" * 46)

    for step in range(1, max_steps + 1):
        percept = env.sense()
        action = agent.act(percept)
        cell = CELL_NAMES[env.agent_pos]
        print(f"گام {step:>2} | خانه {cell} | ادراک: dirty={percept['dirty']}, "
              f"bump={percept['bump']} | عمل: {action}")
        env.execute(action)

        if not env.dirt:
            print("-" * 46)
            print(f"تمام خانه‌ها تمیز شدند در گام {step}.")
            print(env.render())
            return
    print("به سقف گام‌ها رسید.")


if __name__ == "__main__":
    # مثال: خانه‌های B و C کثیف هستند
    env = VacuumEnvironment(dirty_cells=[(0, 1), (1, 0)], start=(0, 0))
    run(env)

    # نسخه تصادفی
    # cells = list(CELL_NAMES.keys())
    # random_dirt = random.sample(cells, random.randint(1, 4))
    # run(VacuumEnvironment(random_dirt, start=random.choice(cells)))