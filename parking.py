print("kia ora, this is the parking meter!")
parktime=4
print(f"Your park time is {parktime}!")
rate=4
cost=0
if parktime>3:
    cost=rate*3
    rate-=2
    parktime -=3
    cost += rate*parktime
    print(f"The cost of parking is ${cost}")
else:
    cost = rate * parktime
    print(f"The cost of parking is ${cost}")