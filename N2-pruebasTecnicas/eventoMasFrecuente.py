logs = [
"ERROR",
"INFO",
"INFO",
"WARNING",
"ERROR",
"ERROR"
]

dic = {}


for e in logs:
    if e in dic:
        dic[e] += 1
    else:
        dic[e] = 1

print(dic)
print(max(dic, key=dic.get))