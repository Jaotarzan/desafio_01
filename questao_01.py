# Fazer um algoritmo para ler o valor do lado de um quadrado e mostrar sua área
# ( lado2 ) e seu perímetro ( 4 x lado ).

lado = float(input('informe o comprimento de um dos lados do quadrado em cm: '))

print(f"O perímetro do quadrado é: {lado*4:.2f}cm, e sua área é: {lado**2:.2f}cm²")