class TemperatureAgent:
    def __init__(self, target=20):
        self.location = 0            # percept: which room the thermostat is sensing now
        self.target = target         # desired temperature (goal value)
        # 2 rooms with initial temperatures
        self.environment = [17, 24]

    def interpret_input(self):
        return self.environment[self.location]  # state: current temperature of this room

    def rule_action(self, state):
        # condition-action rules (no memory, only the current percept)
        if state < self.target:
            print("Heater  ON  in room", self.location, "-> temp:", state)
            self.environment[self.location] = state + 1        # heat up by 1 degree
        elif state > self.target:
            print("Cooler  ON  in room", self.location, "-> temp:", state)
            self.environment[self.location] = state - 1        # cool down by 1 degree
        else:
            print("Room", self.location, "already at", self.target, "-> do nothing")
        # move to the next room (round-robin sensing)
        self.location = (self.location + 1) % len(self.environment)


agent = TemperatureAgent(target=20)
print("Initial temperatures:", agent.environment)
for step in range(8):
    state = agent.interpret_input()
    agent.rule_action(state)
print("Final temperatures:", agent.environment)
