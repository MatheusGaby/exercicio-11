#idade = int(input("Digite a idade: "))
#if idade < 18:  
 #   print("Menor de idade, acesso negado")
#else:
 #   print("Maior de idade, acesso permitido")

def verificar_idade(idade):
    if idade < 18:
        return "Menor de idade, acesso negado"
    else:
        return "Maior de idade, acesso permitido"       
    
idade = int(input("Digite a idade: "))
resultado = verificar_idade(idade)      
print(resultado)

