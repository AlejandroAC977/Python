# encontrar el primer elemento repetido dada un lista

lst = [1,2,3,10,4,10,5,1]
dic = {}

for e in lst:
    if e in dic:
        dic[e] += 1
    else:
        dic[e] = 1

    if dic[e] > 1:
        print(e)
        break

print(dic)
    