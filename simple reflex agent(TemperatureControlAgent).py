class TemperatureAgent:
    def __init__(self, target=20):
        self.location = 0
        self.target = target
        self.environment = [17, 24]

    def perceive(self):
        return self.environment[self.location]

    def rule_action(self, state):
        if state < self.target:
            print("Heater ON in room", self.location, "-> temp:", state)
            self.environment[self.location] = state + 1

        elif state > self.target:
            print("Cooler ON in room", self.location, "-> temp:", state)
            self.environment[self.location] = state - 1

        else:
            print("Room", self.location, "already at", self.target)

        self.location = (self.location + 1) % len(self.environment)

    def all_rooms_at_target(self):
        return all(temp == self.target for temp in self.environment)


agent = TemperatureAgent(target=20)

print("Initial temperatures:", agent.environment)

while not agent.all_rooms_at_target():
    state = agent.perceive()
    agent.rule_action(state)

print("Final temperatures:", agent.environment)
