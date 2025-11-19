#calculadora de desconto
def calcular_preco_final(preco_original, porcentagem_desconto):
    """
    Calcula o preço final após aplicar um desconto.
    """
    #operacoes matematicas basicas
    valor_do_desconto = preco_original * (porcentagem_desconto / 100)
    
    preco_com_desconto = preco_original - valor_do_desconto
    
    return preco_com_desconto

# --- Programa Principal ---
print("--- Calculadora de Desconto ---")

preco = float(input("digite o preço do produto: R$ "))
desconto = float(input("digite a porcentagem de desconto: "))

novo_preco = calcular_preco_final(preco, desconto)

print("\n--- Resultado ---")
print(f"Preço Original: R$ {preco:.2f}")
print(f"Desconto aplicado: {desconto}%")
print(f"Preço Final: R$ {novo_preco:.2f}")