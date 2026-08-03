birds = {
    "sparrow":{"bird":True,"can_fly":True},
    "penguin":{"bird":True,"can_fly":False},
    "ostrich":{"bird":True,"can_fly":False},
    "eagle":{"bird":True,"can_fly":True}
}

bird = input("Enter bird name: ").lower()

if bird in birds:
    if birds[bird]["can_fly"]:
        print(bird, "can fly.")
    else:
        print(bird, "cannot fly.")
else:
    print("Bird not found.")
