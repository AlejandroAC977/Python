numSumar = int(input("Ingresa un numero:"))
print(type(numSumar))
print(numSumar)
print("-----------------")
numL= []
numS = 0

for n in range(numSumar + 1):
    if (n % 2) == 0:
        numL.append(n)
        numS += n
    else:
        pass 
    
print(numL)
print(numS)