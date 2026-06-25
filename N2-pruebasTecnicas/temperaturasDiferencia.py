temp = [20,21,19,30,25,28,40]
max = 0
m=min(temp)

for t in temp:
    r = t - m
    if r > max:
        max = r

print(r) 
