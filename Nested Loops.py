# Part 1 : the Cross
for row in range(5):
    for col in range(5):
        if row == 2 or col == 2:
            print("*", end="")
        else:
            print("-", end="")
    print()

print()  

# Part 2 : the Square
for row in range(5):
    for col in range(5):
        if row == 0 or row == 4 or col == 0 or col == 4:
            print("*", end="")
        else:
            print("-", end="")
    print()