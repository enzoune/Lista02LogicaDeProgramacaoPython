print("\nÁrea do Trapézio")

base_maior = float(input("\nDigite o valor da base maior: "))
base_menor = float(input("Digite o valor da base menor: "))
altura = float(input("Digite o valor da altura: "))

area_trapezio = (base_maior+base_menor)*altura/2

print(f"\nA área do trapézio é: {area_trapezio:.2f} cm²")