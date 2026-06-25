palabra = input("Ingresa una palabra: ")
c = 0
vocales = ["a", "e", "i", "o", "u"]

for character in palabra:
    if character in vocales:
        c += 1
print(c)
