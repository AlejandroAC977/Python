usuarios = [
{"id":1,"activo":True},
{"id":2,"activo":False},
{"id":3,"activo":True}
]
usuarioAc = []

for u in usuarios:
    if u["activo"] == True:
        usuarioAc.append(u["id"])
    

print(usuarioAc)