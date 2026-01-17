import math
#area_pintada = float(input("Digite a área pintada em metros quadrados: "))
#litros_necessarios = area_pintada / 3
#latas_de_tinta = litros_necessarios / 18
#latas_de_tinta = math.ceil(latas_de_tinta)
#usto_total = latas_de_tinta * 80.00
#print(f"Número de latas de tinta necessárias: {latas_de_tinta}")
#print(f"Custo total: R$ {custo_total:.2f}")

def calcular_latas_de_tinta(area_pintada):  
    litros_necessarios = area_pintada / 3
    latas_de_tinta = litros_necessarios / 18
    return math.ceil(latas_de_tinta)
def calcular_custo_total(latas_de_tinta):
    return latas_de_tinta * 80.00
area_pintada = float(input("Digite a área pintada em metros quadrados: "))
latas_de_tinta = calcular_latas_de_tinta(area_pintada)
custo_total = calcular_custo_total(latas_de_tinta)
print(f"Número de latas de tinta necessárias: {latas_de_tinta}")
print(f"Custo total: R$ {custo_total:.2f}") 