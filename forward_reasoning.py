facts = {"A", "B"}

rules = [
    ({"A", "B"}, "C"),
    ({"C"}, "D"),
    ({"D"}, "E")
]

goal = "E"


def forward_reasoning(facts, rules, goal):

    while True:
        new_fact = False

        for conditions, conclusion in rules:

            if conditions.issubset(facts):

                if conclusion not in facts:
                    facts.add(conclusion)

                    print("Derived:", conclusion)

                    new_fact = True

        if goal in facts:
            return True

        if not new_fact:
            return False


if forward_reasoning(facts, rules, goal):
    print("Goal achieved:", goal)
else:
    print("Goal cannot be achieved")
