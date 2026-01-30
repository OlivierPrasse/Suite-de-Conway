import sys

r = int(input()) 
l = int(input()) 

current_line = [r]

for _ in range(l - 1):
    next_line = []
    i = 0
    
    while i < len(current_line):
        count = 1
        while i + 1 < len(current_line) and current_line[i] == current_line[i+1]:
            count += 1
            i += 1
 
        next_line.append(count)
        next_line.append(current_line[i])
        i += 1
        
    current_line = next_line

print(*(current_line))
