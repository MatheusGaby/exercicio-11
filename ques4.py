#valorA = float(input('digite o valor A: '))
#valorB = float(input('digite o valor B: '))     
#valorC = float(input('digite o valor C: ')) 
#if valorA + valorB > valorC and valorA + valorC > valorB and valorB + valorC > valorA:
 #   print('os valores podem formar um triângulo')
#else:
 #   print('os valores não podem formar um triângulo')

def pode_formar_triangulo(a, b, c):
    return a + b > c and a + c > b and b + c > a        
valorA = float(input('Digite o valor A: '))
valorB = float(input('Digite o valor B: '))
valorC = float(input('Digite o valor C: '))
if pode_formar_triangulo(valorA, valorB, valorC):
    print('Os valores podem formar um triângulo')   
else:
    print('Os valores não podem formar um triângulo')

