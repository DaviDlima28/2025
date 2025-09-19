frutas= ["Maçã", "Banana", "Laranja"]

#Ex 01
print("\nlistaFruta: ")
for fruta in frutas:
    print(fruta)

#Ex 02
print("Primeira fruta:", frutas[0])
print("Ultima fruta:", frutas[-1])

#Ex 03
frutas.append("Uva")
frutas.insert(0, "Abacaxi")
print(frutas)

#Ex 04
frutas.remove("Banana")
print(frutas)
frutas.pop()
print(frutas)

#Ex 05
print(frutas)
frutas.append("Maçã")
print(frutas)
b = frutas.count("Maçã")
print(f"A palavra 'maçã' aparece {b} vezes na lista.")

#Ex 06
copia= frutas.copy()
frutas.append("Morango")
print(copia)
print(frutas)

#Ex 07
mais_frutas= ["Kiwi", "Melancia"]
todas_frutas= mais_frutas + frutas
print(todas_frutas)

#Ex 08
print("Posição de 'laranja':", todas_frutas.index("Laranja"))

#Ex 09
if "abacaxi" in todas_frutas:
    print("Abacaxi está na lista!")
else:
    print("Abacaxi não está na lista.")

#Ex 10
todas_frutas.clear()
if not todas_frutas:
    print("A lista todas_frutas está vazia!")

    