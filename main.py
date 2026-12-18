# Desafio da Calculadora com loop 

continuar = "s"


while continuar == "s":

    print(f"""
    === calculadora ===
    1 - Adição
    2 - Subtração
    3 - Multiplicação
    4 - Divisão""")
    operacao = int(input("Escolha uma operação: "))

    n1 = float(input("Digite o primeiro número: "))
    n2 = float(input("Digite o segundo número: "))
    

    if operacao == 1:
        print(f"Resultado: {float(n1+n2)}")
    elif operacao == 2:
        print(f"Resultado: {float(n1-n2)}")
    elif operacao == 3:
        print(f"Resultado: {float(n1*n2)}")
    elif operacao == 4:
        if n2 == 0:
            print("Não é possível dividir por zero.")            
        else:
            print(f"Resultado: {float(n1/n2)}")
    else:
        print("Operação inválida.")


    decisao_continuar = input("Deseja realizar outra operação? s/n: ")
    if decisao_continuar == "n":
        continuar = "n"
        print("Calculadora encerrada.")
