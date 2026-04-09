import random
numero_secreto = random.randint(1, 10)
palpite = int(input("Tente adivinhar o número secreto (entre 1 e 10):"))

if palpite == numero_secreto:
    print("Parabéns! Você acertou!")
elif palpite < numero_secreto:
    print("Muito baixo! O número secreto é maior.")
else:
    print("Muito alto! O número secreto é menor.")

    print("O número secreto era:", numero_secreto)
    