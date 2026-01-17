#nome = input('digite o nome do aluno: ')
#nota1 = float(input('digite a primeira nota: '))
#nota2 = float(input('digite a segunda nota: '))
#nota3 = float(input('digite a terceira nota: '))
#nota4 = float(input('digite a quarta nota: '))
#media = (nota1 + nota2 + nota3 + nota4) / 4
#print(f'a media do aluno {nome} é: {media}')
#if media >= 7:
 #   print('aluno aprovado')
#else:
 #   print('alunoreprovado')

def calcular_media(n1, n2, n3, n4):
    return (n1 + n2 + n3 + n4) / 4
def verificar_situacao(media):
    if media >= 7.0:
        return "Aprovado"
    else:
        return "Reprovado"
    
nome = input("Digite o nome do aluno: ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
nota4 = float(input("Digite a quarta nota: "))
media = calcular_media(nota1, nota2, nota3, nota4)
situacao = verificar_situacao(media)
print(f"Média do aluno {nome}: {media:.2f}")
print(f"Situação: {situacao}")