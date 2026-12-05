#Clínica Vida+ - Atividade 3 do Ciclo Avaliativo.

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
        classificacao = "Obesidade 🚨"

    if verificar_risco and imc >= 30:
        risco = "Risco cardiovascular elevado 🚨"
    else:
        risco = ""
   
    return (classificacao, risco)

# Emitir ficha de triagem do paciente (Atividade 3 do Ciclo Avaliativo).

def emitir_ficha(nome: str, idade: int, peso: float, altura: float) -> None:
    """
    Emite a ficha de triagem do paciente com informações de IMC, classificação e risco.

    Parâmetros:
    nome (str): Nome do paciente.
    idade (int): Idade do paciente.
    peso (float): Peso do paciente em quilogramas.
    altura (float): Altura do paciente em metros.

    Retorna:
    None
    """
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
    # Achei um toque legal adicionar um alerta, caso haja risco de saúde. E não, eu não usei preenchimento automático,  eu pensei e fiz, juro kkkkk.

# Retorno com base no que a atividade pede (Atividade 3 do Ciclo Avaliativo).

emitir_ficha("Maria Souza", 34, 70, 1.75)

emitir_ficha("João Pedro", 45, 95, 1.70)