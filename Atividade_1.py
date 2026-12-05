# Clínica Vida+ - Atividade 1 do Ciclo Avaliativo.

# Calculo do IMC do paciente (Atividade 1 do Ciclo Avaliativo).

def calcular_imc(peso_kg: float, altura_m: float) -> float:
    """
    Calcula o Índice de Massa Corporal (IMC) com base no peso e altura fornecidos.

    Parâmetros:
    peso_kg (float): Peso do paciente em quilogramas.
    altura_m (float): Altura do paciente em metros.

    Retorna:
    float: O valor do IMC calculado.
    """
    if altura_m <= 0:
        return -1  # Retorna -1 para indicar altura inválida
    if peso_kg <= 0:
        return -1  # Retorna -1 para indicar peso inválido

    imc = peso_kg / (altura_m ** 2)
    return round(imc, 1)  # Retorna o IMC arredondado para duas casas decimais OBS: admito que não entendi bem a parte do arredondamento, mas acredito que seja para facilitar a leitura do resultado. mas pq (imc, 1) e não (imc, 2) por exemplo?

# Retorno com base no que a atividade pede (Atividade 1 do Ciclo Avaliativo).

imc = calcular_imc(70, 1.75)
print(f"IMC: {imc}")

imc2 = calcular_imc(95, 1.70)
print(f"IMC: {imc2}")

invalido = calcular_imc(-5, 1.70)
print(f"IMC: {invalido}")