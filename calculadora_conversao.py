# Fabrício
# Calculadora de Conversão: Decimal, Binário, Octal e Hexadecimal

# Função principal do programa
def converter():
    
    # Solicita ao usuário um número decimal
    numero = int(input("Digite um número decimal: "))  # Converte a entrada para inteiro
    
    # Converte para binário
    binario = bin(numero)  # Função bin() converte para base 2
    
    # Converte para octal
    octal = oct(numero)  # Função oct() converte para base 8
    
    # Converte para hexadecimal
    hexadecimal = hex(numero)  # Função hex() converte para base 16
    
    # Exibe os resultados
    print("\n===== RESULTADOS =====")
    print("Decimal:", numero)  # Mostra número original
    print("Binário:", binario)  # Mostra conversão em binário
    print("Octal:", octal)  # Mostra conversão em octal
    print("Hexadecimal:", hexadecimal)  # Mostra conversão em hexadecimal


# Chamada da função principal
converter()  # Executa o programa
