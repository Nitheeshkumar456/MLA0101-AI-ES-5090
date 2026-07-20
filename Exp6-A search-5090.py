graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 2)],
    'C': [('D', 1)],
    'D': []
}

heuristic = {'A':4, 'B':2, 'C':1, 'D':0}

current = 'A'
cost = 0

print(current, end=" ")

while graph[current]:
    next_node = min(graph[current], key=lambda x: x[1] + heuristic[x[0]])
    cost += next_node[1]
    current = next_node[0]
    print(current, end=" ")

print("\nTotal Cost =", cost)
