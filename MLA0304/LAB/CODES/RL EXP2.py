from collections import deque
ROWS=5
COLS=5
START=(0,0)
ITEM=(2,2)
GOAL=(4,4)
OBSTACLES={(1,1),(1,2),(3,2)}
ACTIONS={"UP":(-1,0),"DOWN":(1,0),"LEFT":(0,-1),"RIGHT":(0,1)}
GAMMA=0.9
THETA=0.001
STATES=[((r,c),picked) for r in range(ROWS) for c in range(COLS) if (r,c) not in OBSTACLES for picked in [False,True]]
def terminal(state):
    position,picked=state
    return position==GOAL and picked
def shortest_action(start,target):
    queue=deque([(start,[])])
    visited={start}
    while queue:
        position,path=queue.popleft()
        if position==target:
            return path[0] if path else None
        for action,(dr,dc) in ACTIONS.items():
            nr=position[0]+dr
            nc=position[1]+dc
            nxt=(nr,nc)
            if 0<=nr<ROWS and 0<=nc<COLS and nxt not in OBSTACLES and nxt not in visited:
                visited.add(nxt)
                queue.append((nxt,path+[action]))
    return None
def policy(state):
    position,picked=state
    if terminal(state):
        return None
    if position==ITEM and not picked:
        return "PICK"
    return shortest_action(position,GOAL if picked else ITEM)
def transition(state,action):
    position,picked=state
    if terminal(state):
        return state,0
    if action=="PICK":
        return ((position,True),2) if position==ITEM and not picked else (state,-2)
    dr,dc=ACTIONS[action]
    nr=position[0]+dr
    nc=position[1]+dc
    nxt=(nr,nc)
    if not (0<=nr<ROWS and 0<=nc<COLS) or nxt in OBSTACLES:
        return state,-2
    if nxt==GOAL and picked:
        return (nxt,True),5
    return (nxt,picked),-0.1
V={state:0.0 for state in STATES}
iteration=0
while True:
    delta=0
    for state in STATES:
        if terminal(state):
            continue
        action=policy(state)
        if action is None:
            continue
        next_state,reward=transition(state,action)
        old_value=V[state]
        new_value=reward+GAMMA*V[next_state]
        V[state]=new_value
        delta=max(delta,abs(old_value-new_value))
    iteration+=1
    if delta<THETA:
        break
print("POLICY EVALUATION COMPLETED")
print("Iterations:",iteration)
print("\nVALUE FUNCTION (ITEM NOT PICKED)")
for r in range(ROWS):
    row=[]
    for c in range(COLS):
        row.append(" X " if (r,c) in OBSTACLES else "%5.1f"%V[((r,c),False)])
    print(" ".join(row))
print("\nVALUE FUNCTION (ITEM PICKED)")
for r in range(ROWS):
    row=[]
    for c in range(COLS):
        row.append(" X " if (r,c) in OBSTACLES else "%5.1f"%V[((r,c),True)])
    print(" ".join(row))
print("\nWAREHOUSE ROBOT NAVIGATION")
state=(START,False)
path=[state]
total_reward=0
while not terminal(state):
    action=policy(state)
    next_state,reward=transition(state,action)
    print("Position:",state[0],"Picked:",state[1],"Action:",action,"Reward:",reward)
    total_reward+=reward
    state=next_state
    path.append(state)
    if len(path)>100:
        break
print("\nFINAL PATH")
for position,picked in path:
    print(position,"Picked:",picked)
print("\nTotal Reward:",total_reward)
if terminal(state):
    print("SUCCESS: ITEM DELIVERED!")
