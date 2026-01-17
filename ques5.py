#salarioA = float(input("Digite o salário do funcionário A: "))
#if salarioA <= 1500:
 #   novo_salarioA = salarioA * 1.15
#else:
 #   novo_salarioA = salarioA * 1.10
#print(f"Novo salário do funcionário A: R$ {novo_salarioA:.2f}")

def calcular_novo_salario(salario):
    if salario <= 1500:
        return salario * 1.15
    else:
        return salario * 1.10
salarioA = float(input("Digite o salário do funcionário A: "))
print(f"Novo salário do funcionário A: R$ {calcular_novo_salario(salarioA):.2f}")   
