# Clínica Vida+ - Atividade 5 do Ciclo Avaliativo.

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
   
    if imc < 18.5:
        classificacao = "Abaixo do peso ⚠️"
    elif 18.5 <= imc < 25:
        classificacao = "Peso normal ✅"
    elif 25 <= imc < 29.9:
        classificacao = "Sobrepeso ⚠️"
    else:
        classificacao = "Obesidade"

    if verificar_risco and imc >= 30:
        risco = "Risco cardiovascular elevado 🚨"
    else:
        risco = ""
   
    return (classificacao, risco)

# Emitir ficha de triagem do paciente (Atividade 3 do Ciclo Avaliativo).

def emitir_ficha(nome: str, idade: int, peso: float, altura: float) -> None:
 
    imc = calcular_imc(peso, altura)
    classificacao, alerta = classificar_imc(imc)

    print("===============================")
    print("   CLINICA VIDA+ - TRIAGEM")
    print("===============================")
    print(f"Paciente: {nome}")
    print(f"Idade: {idade} anos")
    print(f"Peso / Altura: {peso} kg / {altura} m")
    print("-------------------------------")
    print(f"IMC: {imc}")
    print(f"Classificação: {classificacao}")
    if alerta == "":
        print("Alerta: Nenhum alerta de risco.")
    else:
        print(f"Alerta: ❌ {alerta}")

# Relatório diário da Clinica (Atividade 4 do Ciclo Avaliativo).

def calcular_imc_medio(lista_imcs: list) -> float:

    if not lista_imcs:
        return 0.0

    soma_imcs = sum(lista_imcs)
    imc_medio = soma_imcs / len(lista_imcs)
    return round(imc_medio, 1)

def contar_classificacoes(lista_imcs: list) -> tuple:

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

# Sistema de piorização de atendimento (Atividade 5 do Ciclo Avaliativo).

def verificar_pressao(sistolica: int, diastolica: int) -> str:
   
    if sistolica >= 180 or diastolica >= 120:
        return "Crise Hipertensiva 🚨"

    elif sistolica >= 140 or diastolica >= 90:
        return "Hipertensão ⚠️"

    elif sistolica >= 130 or diastolica >= 80:
        return "Pressão Elevada ⚠️"

    else:
        return "Normal ✅"

def definir_prioridade(classif_imc: str, classif_pressao: str) -> str:
     
     if classif_pressao == "Crise Hipertensiva 🚨":
        return "URGENTE 🚨"
     elif classif_imc == "Obesidade" or classif_pressao == "Hipertensão ⚠️":
        return "Prioritário ⚠️"
     else:
        return "Normal"

def emitir_ficha_completa(
    nome: str,
    idade: int,
    peso: float,
    altura: float,
    sistolica: int,
    diastolica: int
) -> None:

    imc = calcular_imc(peso, altura)
    classificacao, alerta = classificar_imc(imc)
    classif_pressao = verificar_pressao(sistolica, diastolica)
    prioridade = definir_prioridade(classificacao, classif_pressao)

    print("""
====================================
🏥 CLÍNICA VIDA+ - FICHA COMPLETA
====================================
""")
    print(f"Paciente : {nome}")
    print(f"Idade    : {idade} anos")
    print(f"IMC      : {imc} - {classificacao}")

    if alerta:
        print(f"Alerta IMC: {alerta}")

    print(f"Pressão: {sistolica}/{diastolica} mmHg - {classif_pressao}")
    print("------------------------------------")
    print(f"PRIORIDADE: {prioridade}")
    print("====================================")

# Retorno com base no que a atividade pede (Atividade 5 do Ciclo Avaliativo).

emitir_ficha_completa(
    nome="Carlos Andrade",
    idade=58,
    peso=95,
    altura=1.70,
    sistolica=185,
    diastolica=110
)

emitir_ficha_completa(
    nome="Beatriz Lima",
    idade=29,
    peso=60,
    altura=1.65,
    sistolica=118,
    diastolica=76
)