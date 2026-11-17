from itertools import product


def knowledge_base(p, q):
    return (not p or q) and p


def query(p, q):
    return q


def tt_entails():
    entails = True

    print("P\tQ\tKB\tQuery")

    for p, q in product([False, True], repeat=2):

        kb = knowledge_base(p, q)
        result = query(p, q)

        print(p, q, kb, result, sep="\t")

        if kb and not result:
            entails = False

    return entails


if tt_entails():
    print("Knowledge base entails the query")
else:
    print("Knowledge base does not entail the query")
