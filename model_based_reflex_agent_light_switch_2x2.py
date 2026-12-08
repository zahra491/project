# Model-Based Reflex Agent for the Light Switch Problem (2x2 grid)
#
# Implements MODEL-BASED-REFLEX-AGENT (Russell & Norvig, Fig. 2-12):
#
#   function MODEL-BASED-REFLEX-AGENT(percept) returns an action
#   persistent: state, model, rules, action
#       state  <- UPDATE-STATE(state, action, percept, model)
#       rule   <- RULE-MATCH(state, rules)
#       action <- rule.ACTION
#       return action
#
# The world: 4 rooms in a 2x2 grid, each room has its own light switch.
#   (0,0) (0,1)
#   (1,0) (1,1)
# Goal: turn every light ON.
#
# Unlike the SIMPLE reflex agent (which reacts only to the CURRENT percept
# and therefore re-flips lights it has already turned on), this agent keeps
# an internal STATE (memory) of the whole world:
#   - it remembers the light status of rooms it is NOT standing in,
#   - it knows the effect of its own actions (transition model),
#   - so it visits every room and knows when the goal is done.
#
# Design notes (aligned with Fig. 2-12 and the RobotVacuumCleaner example):
#   - decide_action() ONLY returns the action (no side effects).
#   - act() is the only place that changes the environment / location.
#   - update_state() applies the model of the PREVIOUS action, then
#     corrects it with the new percept.

import random
import sys

# Windows consoles default to cp1252, which cannot print Persian text.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


class ModelBasedReflexAgent:
    def __init__(self):
        # ---- persistent variables of the pseudo-code --------------------

        # state: the agent's current conception of the world state (memory).
        self.environment = {
            (0, 0): random.choice(["ON", "OFF"]),
            (0, 1): random.choice(["ON", "OFF"]),
            (1, 0): random.choice(["ON", "OFF"]),
            (1, 1): random.choice(["ON", "OFF"]),
        }

        self.location = (0, 0)

        # Every room starts as UNKNOWN and is filled in by the percepts.
        self.internal_state = {
            (0, 0): "UNKNOWN",
            (0, 1): "UNKNOWN",
            (1, 0): "UNKNOWN",
            (1, 1): "UNKNOWN",
        }

        self.scan_order = [(0, 0), (0, 1), (1, 1), (1, 0)]

        # model: a description of how the next state depends on the current
        # state and the action (transition model).
        self.model = {
            "turn_on": self.model_turn_on,
            "move": self.model_move,
        }

        # action: the most recent action, initially none.
        self.last_action = None

    # ================= 1. PERCEPT =========================================
    def perceive(self):
        return {
            "location": self.location,
            "light": self.environment[self.location],
        }

    # ============ 2. UPDATE-STATE(state, action, percept, model) ==========
    def update_state(self, percept):
        # (a) apply the transition model of the PREVIOUS action (prediction)
        if self.last_action in self.model:
            self.internal_state = self.model[self.last_action](
                self.internal_state
            )

        # (b) correct the prediction with the new percept (observation).
        # The percept is taken at the current location, so the location
        # itself does not need to be assigned here.
        self.internal_state[percept["location"]] = percept["light"]

    # ---- transition model: how does each action change the state? -------
    def model_turn_on(self, state):
        # flipping the switch always leaves the current light ON
        state[self.location] = "ON"
        return state

    def model_move(self, state):
        # moving only changes the location; the remembered status of the
        # rooms we leave stays as it was last perceived (not re-sensed).
        # The new location is learned from the next percept.
        return state

    # ================= 3. RULE-MATCH(state, rules) ========================
    def rule_match(self):
        current_light = self.internal_state[self.location]

        if current_light == "OFF":
            return "turn_on"

        if not self.all_lights_on():
            return "move"

        return "finish"

    def next_target(self):
        current_index = self.scan_order.index(self.location)

        for i in range(1, len(self.scan_order) + 1):
            target = self.scan_order[
                (current_index + i) % len(self.scan_order)
            ]

            if self.internal_state[target] != "ON":
                return target

        return self.location

    # ---- decision: ONLY returns the action (Fig. 2-12) ------------------
    def decide_action(self):
        return self.rule_match()

    # ================= 4. ACTUATORS =======================================
    def act(self, action):
        if action == "turn_on":
            self.environment[self.location] = "ON"

        elif action == "move":
            self.location = self.next_target()

        # 'finish' -> nothing changes
        self.last_action = action

    def all_lights_on(self):
        return all(
            light == "ON"
            for light in self.internal_state.values()
        )

    # ================= 5. AGENT LOOP ======================================
    def run(self):
        steps = 0
        MAX_STEPS = 40          # safety bound, no endless loop
        finished = False

        while steps < MAX_STEPS:
            percept = self.perceive()            # 1) perceive
            self.update_state(percept)           # 2) update-state
            action = self.decide_action()        # 3) rule-match -> action

            if action == "finish":
                print("تمام چراغ ها روشن هستند.")
                finished = True
                break

            self.act(action)                     # 4) act

            print(
                f"Location: {self.location} | "
                f"Action: {action} | "
                f"State: {self.internal_state}"
            )

            steps += 1

        if not finished:
            print(f"به سقف {MAX_STEPS} قدم رسید؛ هدف محقق نشد.")

        print("\nFinal Environment:")
        for location, light in self.environment.items():
            print(f"{location}: {light}")


if __name__ == "__main__":
    agent = ModelBasedReflexAgent()
    agent.run()
