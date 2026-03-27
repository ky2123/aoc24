import sys
import collections

list1 = []
counts = collections.Counter()

for line in sys.stdin:
    s1, s2 = [int(n) for n in line.split()] 

    list1.append(int(s1))
    counts[s2] += 1 

total = 0 

total = sum(elem * counts[elem] for elem in list1)

print(total)
