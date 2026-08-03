graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('D', 1)],
    'C': [('E', 3)],
    'D': [],
    'E': []
}

visited = []
queue = ['A']

while queue:
    node = queue.pop(0)
    if node not in visited:
        print(node, end=" ")
        visited.append(node)
        neighbours = sorted(graph[node], key=lambda x: x[1])
        for n, h in neighbours:
            queue.append(n)
