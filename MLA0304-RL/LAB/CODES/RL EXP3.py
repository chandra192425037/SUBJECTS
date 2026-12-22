import random
import math
random.seed(42)
PRICES=[100,150,200]
PURCHASE_PROB=[0.8,0.6,0.35]
ROUNDS=10000
EPSILON=0.1
def customer_purchase(price_index):
    return 1 if random.random()<PURCHASE_PROB[price_index] else 0
def epsilon_greedy():
    counts=[0]*len(PRICES)
    revenues=[0.0]*len(PRICES)
    total_revenue=0
    for t in range(ROUNDS):
        if random.random()<EPSILON:
            arm=random.randrange(len(PRICES))
        else:
            averages=[revenues[i]/counts[i] if counts[i]>0 else 0 for i in range(len(PRICES))]
            arm=averages.index(max(averages))
        purchase=customer_purchase(arm)
        reward=PRICES[arm]*purchase
        counts[arm]+=1
        revenues[arm]+=reward
        total_revenue+=reward
    return total_revenue,counts
def ucb():
    counts=[0]*len(PRICES)
    revenues=[0.0]*len(PRICES)
    total_revenue=0
    for t in range(ROUNDS):
        if 0 in counts:
            arm=counts.index(0)
        else:
            ucb_values=[]
            for i in range(len(PRICES)):
                average=revenues[i]/counts[i]
                bonus=300*math.sqrt(2*math.log(t+1)/counts[i])
                ucb_values.append(average+bonus)
            arm=ucb_values.index(max(ucb_values))
        purchase=customer_purchase(arm)
        reward=PRICES[arm]*purchase
        counts[arm]+=1
        revenues[arm]+=reward
        total_revenue+=reward
    return total_revenue,counts
def thompson_sampling():
    successes=[1]*len(PRICES)
    failures=[1]*len(PRICES)
    counts=[0]*len(PRICES)
    total_revenue=0
    for t in range(ROUNDS):
        samples=[]
        for i in range(len(PRICES)):
            samples.append(random.betavariate(successes[i],failures[i]))
        arm=max(range(len(PRICES)),key=lambda i:PRICES[i]*samples[i])
        purchase=customer_purchase(arm)
        reward=PRICES[arm]*purchase
        counts[arm]+=1
        if purchase==1:
            successes[arm]+=1
        else:
            failures[arm]+=1
        total_revenue+=reward
    return total_revenue,counts
eg_revenue,eg_counts=epsilon_greedy()
ucb_revenue,ucb_counts=ucb()
ts_revenue,ts_counts=thompson_sampling()
results={"Epsilon-Greedy":eg_revenue,"UCB":ucb_revenue,"Thompson Sampling":ts_revenue}
print("\nDYNAMIC PRICING RESULTS")
for strategy,revenue in results.items():
    print(strategy,"Revenue: Rs.",revenue)
print("\nPRICE SELECTION COUNTS")
print("Epsilon-Greedy:",eg_counts)
print("UCB:",ucb_counts)
print("Thompson Sampling:",ts_counts)
best_strategy=max(results,key=results.get)
print("\nBEST PRICING STRATEGY:",best_strategy)
print("MAXIMUM REVENUE: Rs.",results[best_strategy])
