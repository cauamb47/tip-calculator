def get_valid_float_input(prompt):
    """Solicita e valida uma entrada de float positiva."""
    while True:
        try:
            value = float(input(prompt).replace(',', '.'))
            if value < 0:
                print("O valor não pode ser negativo. Tente novamente.")
                continue
            return value
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")

def get_valid_int_input(prompt):
    """Solicita e valida uma entrada de número inteiro positivo."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("O número deve ser um inteiro positivo maior que zero. Tente novamente.")
                continue
            return value
        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro.")

def calculate_tip():
    """Calcula a gorjeta e o valor total por pessoa."""
    
    print("=======================================")
    print("      Calculadora de Gorjetas (Tip)    ")
    print("=======================================")

    # 1. Coleta e valida o valor total da conta
    bill = get_valid_float_input("Qual é o valor total da conta? R$ ")

    # 2. Coleta e valida a porcentagem da gorjeta
    tip_percentage = get_valid_float_input("Qual porcentagem de gorjeta você gostaria de dar? (ex: 10, 12, 15) % ")

    # 3. Coleta e valida o número de pessoas
    num_people = get_valid_int_input("Em quantas pessoas a conta será dividida? ")

    # 4. Cálculos
    
    # Converte a porcentagem para um fator decimal
    tip_factor = tip_percentage / 100
    
    # Calcula o valor da gorjeta
    tip_amount = bill * tip_factor
    
    # Calcula o valor total (conta + gorjeta)
    total_bill = bill + tip_amount
    
    # Calcula o valor que cada pessoa deve pagar
    per_person_amount = total_bill / num_people

    # 5. Exibe os resultados
    print("\n=======================================")
    print("             RESULTADOS                ")
    print("=======================================")
    print(f"Valor da Gorjeta ({tip_percentage:.0f}%): R$ {tip_amount:.2f}")
    print(f"Valor Total (Conta + Gorjeta): R$ {total_bill:.2f}")
    print(f"Valor por Pessoa ({num_people} pessoas): R$ {per_person_amount:.2f}")
    print("=======================================")


if __name__ == "__main__":
    calculate_tip()
