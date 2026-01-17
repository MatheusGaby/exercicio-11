#numero = int(input("Digite um número inteiro: "))

#if numero % 2 == 0:
   # print("Par")
#else:
   # print("Ímpar")

def par_ou_impar(numero):
    if numero % 2 == 0:
        return "Par"
    else:
        return "Ímpar"

num = int(input("Digite um número inteiro: "))
print(par_ou_impar(num))