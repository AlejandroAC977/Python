ventas = [
    ("Juan",100),
    ("Ana",200),
    ("Juan",50),
    ("Luis",300),
    ("Ana",100)
]

# lista de tuplas 
print(type(ventas))
print(type(ventas[0]))

dic = {}

for n, num in ventas:
    if n in dic:
        dic[n] += num
    else:
        dic[n] = num

print("diccionario: ", dic)