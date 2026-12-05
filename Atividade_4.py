# Clínica Vida+ - Atividade 4 do Ciclo Avaliativo.

# Relatório diário da Clinica (Atividade 4 do Ciclo Avaliativo).

def calcular_imc_medio(lista_imcs: list) -> float:

    """
    Calcula o IMC médio a partir de uma lista de valores de IMC.

    Parâmetros:
    lista_imcs (list): Lista contendo os valores de IMC.

    Retorna:
    float: O valor do IMC médio arredondado para uma casa decimal.
    """
    if not lista_imcs:
        return 0.0

    soma_imcs = sum(lista_imcs)
    imc_medio = soma_imcs / len(lista_imcs)
    return round(imc_medio, 1)

def contar_classificacoes(lista_imcs: list) -> tuple:
    """
    Conta a quantidade de pacientes em cada classificação de IMC.

    Parâmetros:
    lista_imcs (list): Lista contendo os valores de IMC.

    Retorna:
    tuple: Uma tupla contendo a contagem de pacientes em cada classificação.
           (abaixo_peso, peso_normal, sobrepeso, obesidade)
    """
    abaixo_peso = 0
    peso_normal = 0
    sobrepeso = 0
    obesidade = 0

    for imc in lista_imcs:
        if imc < 18.5:
            abaixo_peso += 1
        elif 18.5 <= imc < 25:
            peso_normal += 1
        elif 25 <= imc < 29.9:
            sobrepeso += 1
        else:
            obesidade += 1

    return (abaixo_peso, peso_normal, sobrepeso, obesidade)

def relatorio_diario_clinica(nome_unidade: str, lista_imcs: list) -> None:
    """
    Emite um relatório diário da clínica com informações sobre o IMC médio e a contagem de pacientes em cada classificação.

    Parâmetros:
    nome_unidade (str): Nome da unidade da clínica.
    lista_imcs (list): Lista contendo os valores de IMC.

    Retorna:
    None
    """
    imc_medio = calcular_imc_medio(lista_imcs)
    abaixo_peso, peso_normal, sobrepeso, obesidade = contar_classificacoes(lista_imcs)

    if not lista_imcs:
        print(f"""
    ╔══════════════════════════════════╗
    ║     RELATÓRIO — TURNO: {nome_unidade.upper()}     ║ 
    ╠══════════════════════════════════╣
        
        Nenhum paciente triado ainda
    ╚══════════════════════════════════╝    
        """)
        return
    else:
        print(f""""
    ╔══════════════════════════════════╗
    ║     RELATÓRIO — TURNO: {nome_unidade.upper()}     ║ 
    ╠══════════════════════════════════╣
        Pacientes Triados: {len(lista_imcs)}
        IMC Médio: {imc_medio}
    ------------------------------------
        Abaixo do peso: {abaixo_peso}
        Peso normal: {peso_normal}
        Sobrepeso: {sobrepeso}
        Obesidade: {obesidade}
    ╚══════════════════════════════════╝  
    """)

# Retorno com base no que a atividade pede (Atividade 4 do Ciclo Avaliativo).

imcs_manha = [22.9, 32.9, 19.5, 27.3, 24.0, 35.1, 21.0]
relatorio_diario_clinica("Manhã", imcs_manha)

relatorio_diario_clinica("Tarde", [])   

# Nesse precisei de um suporte da I.A, não lembrava de jeito nenhum do sum() e do len().