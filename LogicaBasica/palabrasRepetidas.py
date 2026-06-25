palabras = [
    "gato",
    "perro",
    "gato",
    "pez",
    "perro",
    "gato"
]

dic = {}

for p in palabras:
    if p in dic:
        dic[p] += 1
    else:
        dic[p] = 1

print(dic) 