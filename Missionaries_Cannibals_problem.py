from collections import deque

def is_valid(m, c):
    if m < 0 or c < 0 or m > 3 or c > 3:
        return False
    if m > 0 and m > c:
        return False
    if (3 - m) > 0 and (3 - m) < (3 - c):
        return False
    return True

def solve_mc():
    start = (3, 3, 1)  # (Missionaries_left, Cannibals_left, Boat_side)
    goal = (0, 0, 0)
    queue = deque([(start, [start])])
    visited = {start}
    moves = [(1, 0), (2, 0), (0, 1), (0, 2),(1, 1)]
    
    while queue:
        (m, c, boat), path = queue.popleft()
        if (m, c, boat) == goal:
            return path
        for dm, dc in moves:
            if boat == 1:
                nxt = (m - dm, c - dc, 0)
            else:
                nxt = (m + dm, c + dc, 1)
            if is_valid(nxt[0], nxt[1]) and nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [nxt]))
    return None

solution = solve_mc()
print("Missionaries & Cannibals Solution (M_left, C_left, Boat):")
for step in solution:
    print(step)
