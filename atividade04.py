# calculadora de dias de vida
#uso de biblioteca do python
from datetime import date

def calcular_dias_vividos(dia_nasc, mes_nasc, ano_nasc):
    
    data_nascimento = date(ano_nasc, mes_nasc, dia_nasc)
    
    data_hoje = date.today()
    
    diferenca = data_hoje - data_nascimento
    
    return diferenca.days

# --- Programa Principal ---
print("--- Quantos dias você já viveu? ---")

#os pedidos vem separados pra evitar problemas de entendimento
dia = int(input("Dia do nascimento: "))
mes = int(input("Mês do nascimento: "))
ano = int(input("Ano do nascimento (ex: 1990): "))

total_dias = calcular_dias_vividos(dia, mes, ano)

print(f"\nVocê está vivo há aproximadamente {total_dias} dias!")