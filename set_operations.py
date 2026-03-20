set1 = set(map(int, input("Enter numbers for set1 (separated by spaces): ").split()))
set2 = set(map(int, input("Enter numbers for set2 (separated by spaces): ").split()))

print("set1:", set1)
print("set2:", set2)

print("Length of set1:", len(set1))
print("Length of set2:", len(set2))

print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference (set1 - set2):", set1 - set2)
print("Symmetric Difference:", set1 ^ set2)