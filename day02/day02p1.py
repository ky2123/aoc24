import sys
total = 0
for line in sys.stdin:
    line = line.strip()
    line = line.split()
    previous = 0
    flag = False
    increasing = False 
    decreasing = False
#    print(len(line))
    for i in range(len(line)):
      if i > 0:
          if((abs(int(line[i]) - int(line[i-1]))) <= 3 and int(line[i]) != int(line[i-1])):
              flag = True
          else:
              flag = False
              break
          if(int(line[i]) < int(line[i-1])):
              decreasing = True
          else: 
              increasing = True
          if increasing and decreasing:
            flag = False
            break
              
    if flag:
        total += 1
print(total)

