cadena = input("ingresa una cadena: ")
dic = {}

for c in cadena:
    if c in dic:
        dic[c] += 1
    else:
        dic[c] = 1  

print(dic)