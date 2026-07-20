graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('D', 1)],
    'C': [('E', 3)],
    'D': [],
    'E': []
}

current = 'A'
print(current, end=" ")

while graph[current]:
    current = min(graph[current], key=lambda x: x[1])[0]
    print(current, end=" ")
