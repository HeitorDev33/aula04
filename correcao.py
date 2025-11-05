print("Escolha uma opção")
print("1-  impar ou par")
print("2- maior ou menor")
print("3- veja o dobro")


op = int(input("Digite a opção desejada!"))
match op:
    case 1:
        print("1 - Par ou impar")
        num = int(input("Escolha um número: "))
        if num %2 == 0:
            print(f"{num} é par.")
        else:
            print(f"{num} é imapar. ")
    case 2:
        print("2 - Maior ou Menor")
        x = int(input("Escolha o 1º número: "))
        y = int(input("Escolha o 2º número: "))
        if x > y:
            print(f"{x} é maior que {y}")
        elif x < y:
            print(f"{x} é menor que {y}")
    case 3:
        a = int(input("Escolha um número: "))
        dobro = a * 2
        print(f"O dobro de {a} é {dobro}")
    case _:
        print("Opção inválida")