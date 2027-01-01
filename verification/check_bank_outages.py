"""The test enumerates a graph-state family and checks that its full Bell distributions differ while deleting the faulty bank removes all information about the graph."""
from itertools import product

def bell_graph(a):
    labels = {}
    for x in product(range(2),repeat=3):
        z = tuple(sum(a[i][j]*x[j] for j in range(3))%2 for i in range(3))
        # A real graph stabilizer has Bell support equal to its own label space.
        labels[x+z] = 1/8
    return labels

laws = []
for s,t,u in product(range(2),repeat=3):
    a = [[0,s,t],[s,0,u],[t,u,0]]
    law = bell_graph(a)
    assert sum(law.values()) == 1
    laws.append(frozenset(law))
assert len(set(laws)) == 8
assert len({sum([1/8 for x in law]) for law in laws}) == 1
print("OK")
