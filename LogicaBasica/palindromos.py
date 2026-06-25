cad = input("insertar palabra:")
ca = ""

for c in cad:
    ca = c + ca

print("inversion: ", ca)

if ca == cad:
    print("es palindromo")
else:
    print("no es palindromo")