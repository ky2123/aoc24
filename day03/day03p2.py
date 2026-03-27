import re
import sys
total = 0
line = sys.stdin.read().replace('\n','')
line = line.strip()
line = re.sub(r"don't\(\).*?do\(\)",'', line)
line = re.sub(r"don't\(\).*",'',line)
x = re.findall(r'mul\((\d+),(\d+)\)', line)
for n1, n2 in x:
    total += int(n1) * int(n2)
print(total)

