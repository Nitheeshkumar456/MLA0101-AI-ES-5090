from collections import deque

def water_jug(jug1, jug2, target):
    visited = set()
    queue = deque([((0, 0), [])])

    while queue:
        (a, b), path = queue.popleft()

        if (a, b) in visited:
            continue

        visited.add((a, b))
        path = path + [(a, b)]

        if a == target or b == target:
            return path

        next_states = [
            (jug1, b),
            (a, jug2),
            (0, b),
            (a, 0),
            (max(0, a-(jug2-b)), min(jug2, b+a)),
            (min(jug1, a+b), max(0, b-(jug1-a)))
        ]

        for state in next_states:
            if state not in visited:
                queue.append((state, path))

path = water_jug(4, 3, 2)

print("Steps:")
for step in path:
    print(step)
