#ano=int(input("Digite o ano: "))
#if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
 #   print(f'O ano {ano} é bissexto')
#else:
 #   print(f'O ano {ano} não é bissexto')

def eh_bissexto(ano):
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
ano = int(input("Digite o ano: "))
if eh_bissexto(ano):        
    print(f'O ano {ano} é bissexto')
else:   
    print(f'O ano {ano} não é bissexto')        