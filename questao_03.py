# Fazer um algoritmo para ler os valores da base e altura de um retângulo e mostrar
# seu perímetro ( 2 x ( base + altura ) ) e sua área ( base x altura ).

base = float(input("Informe a base do retângulo: "))
altura = float(input("Informe a altura do retângulo: "))

print(f"O perímetro do retângulo é: { 2 * ( base + altura ) }cm, a área do retângulo é: { base * altura }cm²")