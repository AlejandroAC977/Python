a = int(input())
b = int(input())
c = int(input())

if a == b == c:
    print("Todos son iguales")
else:
    mayor = a

    if b > mayor:
        mayor = b

    if c > mayor:
        mayor = c

    print("El mayor es", mayor)