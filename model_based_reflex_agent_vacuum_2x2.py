class ModelBasedReflexAgent:
    def __init__(self):
        self.location = (0, 0)
        self.state = {
            (0, 0): "unknown",
            (0, 1): "unknown",
            (1, 0): "unknown",
            (1, 1): "unknown"
        }

        self.model = {
            "suck": self._model_suck,
            "go_to_target": self._model_move
        }

        self.rules = [
            ("dirty", "suck"),
            ("unknown_or_dirty", "go_to_target"),
            ("all_clean", "finish")
        ]

        self.environment = {
            (0, 0): "dirty",
            (0, 1): "dirty",
            (1, 0): "dirty",
            (1, 1): "dirty"
        }

    def perceive(self):
        return {
            "location": self.location,
            "status": self.environment[self.location]
        }

    def update_state(self, percept, action):
        self.location = percept["location"]
        self.state[self.location] = percept["status"]

        if action in self.model:
            self.model[action]()

    def _model_suck(self):
        self.state[self.location] = "clean"
        self.environment[self.location] = "clean"

    def _model_move(self):
        pass

    def rule_match(self):
        if self.state[self.location] == "dirty":
            return "suck"

        if self._next_target() is not None:
            return "go_to_target"

        if self.all_clean():
            return "finish"

        return "go_to_target"

    def _next_target(self):
        for cell in self.state:
            if self.state[cell] in ["dirty", "unknown"]:
                return cell

        return None

    def decide_action(self):
        return self.rule_match()

    def act(self, action):
        if action == "suck":
            self.environment[self.location] = "clean"
            self.state[self.location] = "clean"

        elif action == "go_to_target":
            target = self._next_target()

            if target is not None:
                self.location = target

        elif action == "finish":
            print("تمام خانه‌ها تمیز شدند.")

    def all_clean(self):
        return all(status == "clean" for status in self.state.values())

    def run(self, max_steps=20):
        step = 0
        last_action = None

        while step < max_steps:
            percept = self.perceive()
            self.update_state(percept, last_action)

            action = self.decide_action()

            print(f"Step {step + 1}")
            print(f"Location: {self.location}")
            print(f"Percept: {percept}")
            print(f"Internal State: {self.state}")
            print(f"Action: {action}")
            print("-" * 30)

            if action == "finish":
                break

            self.act(action)
            last_action = action
            step += 1


if __name__ == "__main__":
    agent = ModelBasedReflexAgent()
    agent.run()
