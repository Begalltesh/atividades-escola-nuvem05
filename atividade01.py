#calculadora de gorjeta
def calcular_gorjeta(valor_conta, porcentagem_gorjeta):
    """
    Calcula o valor da gorjeta.
    Entrada: valor da conta e porcentagem.
    Saída: valor calculado da gorjeta.
    """
    gorjeta = valor_conta * (porcentagem_gorjeta / 100)
    return gorjeta

print("--- Calculadora de Gorjeta ---")

# a pessoa vai inserir dados aqui
valor = float(input("Qual o valor total da conta? R$ "))
porcentagem = float(input("Qual a porcentagem da gorjeta? (ex: 10% (ps: so digite numeros e nada mais)): "))

valor_da_gorjeta = calcular_gorjeta(valor, porcentagem)

print(f"O valor da gorjeta é: R$ {valor_da_gorjeta:.2f}")
print(f"Total a pagar: R$ {valor + valor_da_gorjeta:.2f}")