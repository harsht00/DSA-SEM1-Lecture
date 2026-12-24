first = [2, 8, 15, 23]
second = [4, 9, 16, 20, 30]
merged = []
i = j = 0
while i < len(first) and j < len(second):
    if first[i] <= second[j]:
        merged.append(first[i]); i += 1
    else:
        merged.append(second[j]); j += 1
merged.extend(first[i:])
merged.extend(second[j:])
print("Merged list:", merged)
