import sys
list1 = []
list2 = []
for line in sys.stdin:
    s1, s2 = line.split()
    list1.append(int(s1))
    list2.append(int(s2)) 
list1.sort()
list2.sort()
#print(list1)
#print(list2)    
distance = 0
for n1, n2 in zip(list1, list2): 
    distance += abs(n1 - n2)
print(distance)
