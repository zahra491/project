class LightSwitchAgent:
    def __init__(self):
        self.location = (0, 0)  # percept
        # 2x2 grid: lights of the four rooms
        self.environment = [['off', 'on'],
                            ['off', 'off']]
        self.goal = 'on'  # desired state of every light

    def interpret_input(self):
        r, c = self.location
        return self.environment[r][c]  # state

    def rule_action(self, state):
        if state != self.goal:          # light is OFF -> turn it ON
            print("Turning light", self.location, "ON")
            r, c = self.location
            self.environment[r][c] = 'on'
        else:                           # light is already ON -> move on
            print("Light at", self.location, "is already ON, moving to the next room")
            r, c = self.location
            c += 1
            if c == 2:                  # end of row -> next row
                c = 0
                r += 1
            if r == 2:                  # last row -> wrap to top-left
                r = 0
            self.location = (r, c)


agent = LightSwitchAgent()
print("Initial environment:", agent.environment)
for _ in range(7):
    state = agent.interpret_input()
    agent.rule_action(state)
print("Final environment:", agent.environment)
