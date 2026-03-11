tupla_vazia = ()
tupla_numeros = (1, 2, 3, 4, 5)
tupla_mista = (1, "texto", 3.14, True)
tupla_um_elemento = (42,)

print(tupla_numeros[0])
print(tupla_mista[1])

for elemento in tupla_numeros:
    print(elemento)

a, b, c = (10, 20, 30)
print(a, b, c)

print(len(tupla_numeros))
print(tupla_numeros.count(2))
print(tupla_numeros.index(3))