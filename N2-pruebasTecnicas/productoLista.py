#obtener el producto de todos los elementos de la lista excepto la posicion actual

lst = [5,3,8,2,1]
lst2 = []

for e in lst:
    m=1
    c = lst.index(e)
    for i in lst:
        if lst.index(i) != c:
            m = m * i
        else: 
            pass
    
    lst2.append(m)
    
print(lst2)

# solucion mejorada en tanto a rendimiento 

lstp = [5,3,8,2,1]

resultado = []

for pos, _ in enumerate(lstp):

    producto = 1

    for i, valor in enumerate(lstp):

        if i != pos:
            producto *= valor

    resultado.append(producto)

print("-----"   )
print(resultado)