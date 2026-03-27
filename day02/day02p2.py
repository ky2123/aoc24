import sys
from collections import defaultdict
total = 0
def check(line):
    increasing = False
    decreasing = False
    for i in range(1, len(line)):
        if(abs(int(line[i]) - int(line[i-1])) <= 3 and int(line[i]) != int(line[i-1])):
           pass 
        else:
            bad_index = i
            return bad_index 
        if(int(line[i]) < int(line[i-1])):
            decreasing = True
        else:
            increasing = True
        if increasing and decreasing:
            bad_index = i
            return bad_index 
    return None
def find_dupe(line):
    duplicates = defaultdict(list)
    for index, element in enumerate(line):
        duplicates[element].append(index)
    result = {key: value for key, value in duplicates.items() if len(value) > 1}
    values = [] 
    for key, indices in result.items():
        values.extend(indices)
    return values
for line in sys.stdin:
    line = line.strip()
    line = line.split()
    bad_index = check(line) 
    if check(line) is None:
        total += 1
    elif find_dupe(line):
        line.pop(min(find_dupe(line)))
        if check(line) is None:
            total += 1
    else:
       line.pop(bad_index-1)
       if check(line) is None:
            total += 1
print(total)
# this idead does not work becaue we must remove the bad level and not just ignore it

