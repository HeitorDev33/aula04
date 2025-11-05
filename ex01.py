print("Escolha uma opção!")
print("1- Verificar se é par ou impar")
print("2- Comparar dois numeros")
print("3- Calcular o dobro de um numero")

opcao = input(":")

match opcao:
    case "1":
        numero = int(input("Digite um numero!"))
        if numero  % 2 == 0:
         print("O numero é par")
        else:
            print("O numero é impar")
    case "2":
        n1 = float(input("Digite o 1º numero!"))
        n2 = float(input("Digite o 2º numero!"))
        if n1 > n2:
            print("O primeiro é maior")
        elif n2 > n1:
            print("O segundo é maior")
        else:
            print("Os números são iguais")     
    case "3":
        valor = float(input("Digite um valor:"))
        dobro = valor * 2
        print("O dobro do valor é:")
    case _:
        print("Opção invalida!")    