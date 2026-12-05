class VacuumAgent:
    def __init__(self):
        self.location = (0, 0)  # percept: current location
        # 2x2 grid: rows x cols
        self.environment = [['dirty', 'dirty'],
                            ['clean', 'dirty']]

    def percept(self):
        # 1) perceiving the current cell
        r, c = self.location
        return self.environment[r][c]

    def interpret_input(self, raw_percept):
        # 2) converting the raw percept into a usable state
        return raw_percept  # state = 'dirty' or 'clean'

    def match_rules(self, state):
        # 3) condition-action rules of the simple reflex agent
        if state == 'dirty':
            return 'suck'
        else:
            return 'move'

    def act(self, action):
        # 4) applying the chosen action to the environment
        r, c = self.location
        if action == 'suck':
            print("Suck   -> cleaning cell", self.location)
            self.environment[r][c] = 'clean'
        elif action == 'move':
            c += 1
            if c == 2:              # end of row -> next row
                c = 0
                r += 1
            if r == 2:              # end of grid -> wrap to (0,0)
                r = 0
            self.location = (r, c)
            print("Move   -> now at cell", self.location)

    def all_clean(self):
        return all(cell == 'clean' for row in self.environment for cell in row)


agent = VacuumAgent()
print("Initial environment:", agent.environment)

step = 1
while not agent.all_clean():
    print("--- step", step, "---")
    raw = agent.percept()                       # 1) perceive
    state = agent.interpret_input(raw)          # 2) interpret
    action = agent.match_rules(state)          # 3) match rules
    agent.act(action)                          # 4) act
    step += 1

print("Final environment:", agent.environment)
print("Total steps:", step - 1)
