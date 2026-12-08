class WeightSortAgent:
    def __init__(self):
        self.location = 0
        self.environment = [35, 12, 50, 8, 27, 63, 19, 44, 5, 31]

    def interpret_input(self):
        # ادراک دو وزن مجاور
        if self.location == len(self.environment) - 1:
            return 'end'

        return (
            self.environment[self.location],
            self.environment[self.location + 1]
        )

    def rule_action(self, state):
        # قانون 1: رسیدن به انتهای محیط
        if state == 'end':
            self.location = 0
            return False

        # قانون 2: اگر وزن‌ها نامرتب باشند، جابه‌جا شوند
        if state[0] > state[1]:
            i = self.location

            self.environment[i], self.environment[i + 1] = (
                self.environment[i + 1],
                self.environment[i]
            )

            print(f"Swap {state[0]} and {state[1]}")
            self.location += 1
            return True

        # قانون 3: اگر مرتب باشند، حرکت به خانه بعد
        else:
            self.location += 1
            return False


agent = WeightSortAgent()

print("Initial environment:", agent.environment)

# تکرار پیمایش تا زمانی که جابه‌جایی لازم باشد
while True:
    agent.location = 0
    swapped = False

    # بررسی 9 زوج مجاور
    for _ in range(len(agent.environment) - 1):
        state = agent.interpret_input()
        result = agent.rule_action(state)

        if result:
            swapped = True

    print("Current environment:", agent.environment)

    # اگر هیچ جابه‌جایی انجام نشد، مرتب‌سازی کامل است
    if not swapped:
        break

print("Final environment:", agent.environment)
print("Sorted?", agent.environment == sorted(agent.environment))
