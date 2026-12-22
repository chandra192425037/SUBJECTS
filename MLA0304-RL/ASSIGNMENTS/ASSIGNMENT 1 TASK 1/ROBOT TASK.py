SIZE, START, GOAL = 5, (0, 0), (4, 4)
OBSTACLES, RESTRICTED, TRAFFIC = {(1, 1), (2, 3)}, {(3, 1)}, {(2, 2)}
ACTIONS = {"UP": (0, 1), "DOWN": (0, -1), "LEFT": (-1, 0), "RIGHT": (1, 0), "WAIT": (0, 0)}
GAMMA = 0.95

def dist(p):
    return abs(GOAL[0] - p[0]) + abs(GOAL[1] - p[1])

def step(pos, battery, action):
    dx, dy = ACTIONS[action]
    nxt = (pos[0] + dx, pos[1] + dy)
    energy = 0.2 if action == "WAIT" else 1.0
    reward, event = -1.0 - 0.5 * energy, "ok"
    inside = 0 <= nxt[0] < SIZE and 0 <= nxt[1] < SIZE
    if not inside or nxt in OBSTACLES:
        reward, nxt, event = reward - 50, pos, "collision"
    elif nxt in RESTRICTED:
        reward, event = reward - 30, "restricted"
    elif nxt in TRAFFIC:
        reward, event = reward - 5, "traffic"
    reward += 2 * (dist(pos) - dist(nxt))
    battery = round(battery - energy, 1)
    done = False
    if nxt == GOAL:
        reward, event, done = reward + 100, "goal", True
    elif battery <= 0:
        reward, event, done = reward - 100, "battery empty", True
    return nxt, battery, reward, done, event

def run(name, actions):
    pos, battery, total, disc = START, 20.0, 0.0, 0.0
    print(f"\n{name}")
    print(f"{'t':>2} {'action':<6} {'next':<7} {'battery':>7} {'reward':>7}  event")
    for t, a in enumerate(actions):
        pos, battery, r, done, event = step(pos, battery, a)
        total += r
        disc += GAMMA ** t * r
        print(f"{t + 1:>2} {a:<6} {str(pos):<7} {battery:>7.1f} {r:>7.1f}  {event}")
        if done:
            break
    print(f"Total reward = {total:.1f} | Discounted return (gamma={GAMMA}) = {disc:.2f}")

if __name__ == "__main__":
    run("Path A (safe route)", ["UP"] * 4 + ["RIGHT"] * 4)
    run("Path B (careless route)",
        ["RIGHT", "RIGHT", "UP", "UP", "UP", "RIGHT", "UP", "UP", "RIGHT"])
