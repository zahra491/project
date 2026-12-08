class VacuumAgent:
    def __init__(self):
        self.location = (0, 0)
        self.environment = [['dirty', 'dirty'],
                           ['clean', 'dirty']]

    def perceive(self):
        r, c = self.location
        return self.environment[r][c]

    def rule_action(self, percept):
        if percept == 'dirty':
            print("Cleaning cell", self.location)
            r, c = self.location
            self.environment[r][c] = 'clean'
        else:
            print("Moving to the next cell")
            r, c = self.location
            c += 1

            if c == 2:
                c = 0
                r += 1

            if r == 2:
                r = 0

            self.location = (r, c)

    def all_clean(self):
        return all(cell == 'clean'
                   for row in self.environment
                   for cell in row)


agent = VacuumAgent()

print("Initial environment:", agent.environment)

while not agent.all_clean():
    percept = agent.perceive()
    agent.rule_action(percept)

print("Final environment:", agent.environment)
