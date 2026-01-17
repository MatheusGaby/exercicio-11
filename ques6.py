#peso=float(input("Digite o peso da pessoa em kg: "))
#altura=float(input("Digite a altura da pessoa em metros: "))
#imc=peso/(altura**2)
#if imc<18.5:
 #   print("Abaixo do peso") 
#elif imc>=18.5 and imc<25:
#    print("Peso normal")
#else:
 #   print("Acima do peso")

def calcular_imc(peso, altura):
    return peso / (altura ** 2)
def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif 18.5 <= imc < 25:
        return "Peso normal"
    else:
        return "Acima do peso"
peso = float(input("Digite o peso da pessoa em kg: "))
altura = float(input("Digite a altura da pessoa em metros: "))
imc = calcular_imc(peso, altura)
classificacao = classificar_imc(imc)    
print(f"IMC: {imc:.2f}")
print(f"Classificação: {classificacao}")        
