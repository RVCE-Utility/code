import heapq

def heuristic(state, goal):
    h = 0
    for i in range(9):
        if state[i] != 0:
            p = goal.index(state[i])
            h += abs(i // 3 - p // 3) + abs(i % 3 - p % 3)
    return h

def moves(state):
    result = []
    zero = state.index(0)
    r, c = zero // 3, zero % 3
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new = list(state)
            new[zero], new[nr * 3 + nc] = new[nr * 3 + nc], new[zero]
            result.append(tuple(new))
    return result

def a_star(start, goal):
    pq = [(heuristic(start, goal), 0, start, [start])]
    visited = set()
    while pq:
        f, g, state, path = heapq.heappop(pq)
        if state == goal:
            return path
        if state in visited:
            continue
        visited.add(state)
        for next_state in moves(state):
            if next_state not in visited:
                new_g = g + 1
                new_f = new_g + heuristic(next_state, goal)
                heapq.heappush(pq, (new_f, new_g, next_state, path + [next_state]))
    return None

def display(state):
    for i in range(0, 9, 3):
        print(*state[i:i+3])
    print()

print("Enter Initial State (0 for blank):")
start = tuple(map(int, input().split()))
print("Enter Goal State (0 for blank):")
goal = tuple(map(int, input().split()))
path = a_star(start, goal)
if path:
    print("\nSequence of moves:\n")
    for i, state in enumerate(path):
        print("Step", i)
        display(state)
    print("Total moves:", len(path) - 1)
else:
    print("No solution exists.")
