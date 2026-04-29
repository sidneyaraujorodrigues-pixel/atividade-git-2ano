
numero_secreto = 5

palpite = int(input("Tente adivinhar o número (1 a 10): "))

if palpite == numero_secreto:
    print("Acertou!")
else:
    print("Errou! O número era", numero_secreto)
