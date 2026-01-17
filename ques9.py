#idade=int(input("Digite a idade do nadador: "))
#if idade <= 9:
#    print("Categoria: Mirim")
#elif idade <= 14:       
#    print("Categoria: Infantil")
#elif idade <= 19:
 #   print("Categoria: Junior")
#elif idade <= 25:
 #   print("Categoria: Sênior")
#else:
 #   print("Categoria: Master")

def classificar_nadador(idade):
    if idade <= 9:
        return "Mirim"
    elif idade <= 14:       
        return "Infantil"
    elif idade <= 19:
        return "Junior"
    elif idade <= 25:
        return "Sênior"
    else:
        return "Master"
idade = int(input("Digite a idade do nadador: "))
categoria = classificar_nadador(idade)  
print(f"Categoria: {categoria}")
