scores = [85, 90, 78, 92, 88]
print("scores:", scores)

print("HIghest scores:", max(scores))
print("Lowest scores:", min(scores))

sum_of_scores = sum(scores)
total_members_of_scores = len(scores)
aversge_of_scpres = sum_of_scores / total_members_of_scores
print("Average scores:", aversge_of_scpres)

count = 0
for x in scores:
    if x > 85:
        count += 1
print("scores above:", count)

scores.sort(reverse=True)
print("Sorteed scores:", scores)
    