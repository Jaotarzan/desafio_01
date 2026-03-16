# Construir um algoritmo para ler o raio de uma circunferência e
# mostrar o perímetro ( 2 x π x raio ) e a área ( π x raio2 ). Utilize o π como constante.

import math

raio = float(input('informe o comprimento do raio da circunferência em cm: '))

print(f"O perímetro da circuferência é: {2 * math.pi * raio:.2f}cm, e sua área é: {math.pi * raio**2:.2f}cm²")
