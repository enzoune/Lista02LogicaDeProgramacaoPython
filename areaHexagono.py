import math
print("Área do hexágono")

lado_hexagono = float(input("Digite o valor do lado do hexágono: "))

raiz_3 = math.sqrt(3)
area_hexagono = 3*(lado_hexagono**2)*raiz_3/2

print(f"A área do hexágono é: {area_hexagono:.2f} m²")