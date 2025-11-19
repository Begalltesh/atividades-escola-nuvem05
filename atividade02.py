# verificador de palindromo

def verifica_palindromo(texto):
    #aqui tudo que for digitado vai ser transformado em minusculo, pra facilitar a vida
    texto_limpo = texto.lower()
    
    # remocao de espacos, pra ajudar em frases, tipo, sla, "Socorram Me, Subi No Onibus Em Marrocos"
    texto_limpo = texto_limpo.replace(" ", "")
    
   #inversao do texto seguido de um truque bobo do python pra ler de tras pra frente
    texto_invertido = texto_limpo[::-1]
    
    # verifica se ta igual
    if texto_limpo == texto_invertido:
        return True
    else:
        return False

# --- Programa Principal ---
print("--- É Palíndromo? ---")
frase = input("Digite uma palavra ou frase: ")

resultado = verifica_palindromo(frase)

if resultado == True:
    print("Sim")
else:
    print("Não")