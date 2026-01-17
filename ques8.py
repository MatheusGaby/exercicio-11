#valorcasa=float(input("Digite o valor da casa: "))
#salario=float(input("Digite o salário do comprador: "))
#anos=int(input("Digite em quantos anos o comprador deseja pagar: "))
#prestacao_mensal=valorcasa/(anos*12)
#if prestacao_mensal > salario*0.3:
 #   print("Empréstimo negado")
#else:
 #   print("Empréstimo aprovado")

def calcular_prestacao_mensal(valor_casa, anos):
    return valor_casa / (anos * 12)     
def verificar_emprestimo(prestacao_mensal, salario):
    if prestacao_mensal > salario * 0.3:
        return "Empréstimo negado"
    else:
        return "Empréstimo aprovado"
valor_casa = float(input("Digite o valor da casa: "))
salario = float(input("Digite o salário do comprador: "))
anos = int(input("Digite em quantos anos o comprador deseja pagar: "))
prestacao_mensal = calcular_prestacao_mensal(valor_casa, anos)
print(verificar_emprestimo(prestacao_mensal, salario))