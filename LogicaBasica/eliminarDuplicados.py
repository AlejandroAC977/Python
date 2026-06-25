numeros = [1,2,3,2,5,1,6,3,7]
num = []

for n in numeros:
    if n in num:
        pass
    else:
        num.append(n)

print(num)