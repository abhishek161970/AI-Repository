def is_variable(x):
    return x.startswith("?")


def unify(a, b):

    if a == b:
        return {}

    if is_variable(a):
        return {a: b}

    if is_variable(b):
        return {b: a}

    return None


def resolve(literal1, literal2):

    sign1, predicate1, arg1 = literal1
    sign2, predicate2, arg2 = literal2

    if predicate1 != predicate2:
        return False

    if sign1 == sign2:
        return False

    substitution = unify(arg1, arg2)

    if substitution is not None:
        print("Substitution:", substitution)
        print("Empty clause derived")
        return True

    return False


literal1 = (True, "Mortal", "?x")
literal2 = (False, "Mortal", "Socrates")

if resolve(literal1, literal2):
    print("Contradiction found")
    print("Resolution successful")
else:
    print("Resolution failed")
