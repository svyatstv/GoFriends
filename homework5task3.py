print("     x", end="")
for i in range(1, 11):
    print(f"{i:6}", end="")
print()
for i in range(0, 70):
    print(f"_", end="")
print()
for y in range(1, 11):
    print(f"{y:6}"+"|", end="") 
    for x in range(1, 11):
        print(f"{x*y:6}", end="") 
    print("\n""      |")