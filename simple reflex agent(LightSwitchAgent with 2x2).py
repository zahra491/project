class LightSwitchAgent:
    def __init__(self):
        self.location = (0, 0)
        self.environment = [['off', 'on'],
                           ['off', 'off']]
        self.goal = 'on'

    def perceive(self):
        r, c = self.location
        return self.environment[r][c]

    def rule_action(self, state):
        if state != self.goal:
            print("Turning light", self.location, "ON")
            r, c = self.location
            self.environment[r][c] = 'on'
        else:
            print("Light at", self.location, "is already ON, moving")
            r, c = self.location
            c += 1

            if c == 2:
                c = 0
                r += 1

            if r == 2:
                r = 0

            self.location = (r, c)

    def all_lights_on(self):
        return all(light == 'on'
                   for row in self.environment
                   for light in row)


agent = LightSwitchAgent()

print("Initial environment:", agent.environment)

while not agent.all_lights_on():
    state = agent.perceive()
    agent.rule_action(state)

print("Final environment:", agent.environment)
