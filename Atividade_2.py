# Clínica Vida+ - Atividade 2 do Ciclo Avaliativo.

# Calculo do IMC do paciente (Atividade 1 do Ciclo Avaliativo).

def calcular_imc(peso_kg: float, altura_m: float) -> float:
    
    if altura_m <= 0:
        return -1
    if peso_kg <= 0:
        return -1

    imc = peso_kg / (altura_m ** 2)
    return round(imc, 1) 

# Classificação do IMC e verificação de risco (Atividade 2 do Ciclo Avaliativo).

def classificar_imc(imc: float, verificar_risco: bool = True) -> tuple:
    """
    Classifica o IMC em categorias e verifica o risco associado.

    Parâmetros:
    imc (float): O valor do IMC a ser classificado.
    verificar_risco (bool): Indica se deve verificar o risco associado à classificação.

    Retorna:
    tuple: Uma tupla contendo a classificação do IMC e, se solicitado, o risco associado.
    """
    if imc < 18.5:
        classificacao = "Abaixo do peso ⚠️"
    elif 18.5 <= imc < 25:
        classificacao = "Peso normal ✅"
    elif 25 <= imc < 29.9:
        classificacao = "Sobrepeso ⚠️"
    else:
        classificacao = "Obesidade 🚨"

    if verificar_risco and imc >= 30:
        risco = "Risco cardiovascular elevado 🚨"
    else:
        risco = ""
   
    return (classificacao, risco)

# Retorno com base no que a atividade pede (Atividade 2 do Ciclo Avaliativo).

classif, alerta = classificar_imc(22.9)
print(f"{classif} {alerta}")

classif2, alerta2 = classificar_imc(32.9)
print(f"{classif2} {alerta2}")

classif3, alerta3 = classificar_imc(27.3, verificar_risco=False)
print(f"{classif3} {alerta3}")

# Admito que o preenchimento automático me ajudou demais aqui! Não faço ideia o que é uma "Tuple" e como ela funciona, mas pelo que entendi é uma forma de agrupar valores em uma única variável. Tipo uma lista? ai no return ela devolve esses valores, certo? tá ficando complexo demais isso aqui heim kkkk.