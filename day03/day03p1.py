import re 
import sys
total = 0
for line in sys.stdin:
    line = line.strip()
    x = re.findall(r'mul\((\d+),(\d+)\)', line)
    for n1, n2 in x:
        total += int(n1) * int(n2)
print(total)
