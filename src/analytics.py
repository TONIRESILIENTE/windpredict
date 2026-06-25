# src/analytics.py

# Constantes de Engenharia Operacional (Configuração do Ativo)
TEMP_BASE = 40.0          # °C (Temperatura em repouso com o ativo ligado)
FATOR_AQUECIMENTO = 0.02  # °C por kW (Aquecimento proporcional ao esforço)
LIMIAR_TOLERANCIA = 15.0  # °C (Margem máxima de desvio térmico aceitável)


def avaliar_eficiencia_termica(dados_validados: dict) -> dict:
    """
    Analisa a correlação entre a potência gerada e o aquecimento da gearbox.
    Retorna o diagnóstico e as métricas de desvio calculadas.
    """
    potencia = dados_validados["potencia_ativa"]
    temp_real = dados_validados["temperatura_gearbox"]

    # WHY: Modelo linear baseado na física do ativo.
    # Se a turbina gera 1000 kW, o aquecimento esperado é 1000 * 0.02 = 20°C.
    # Somado à temperatura base de 40°C, a temperatura esperada seria 60°C.
    temp_esperada = TEMP_BASE + (potencia * FATOR_AQUECIMENTO)

    # WHY: Calcula o desvio absoluto acima do esperado.
    desvio = temp_real - temp_esperada

    # WHY: Aplica o princípio de "Fail Safely". O veredito é um booleano simples.
    # Uma anomalia só é disparada se o desvio for estritamente maior que o nosso limiar de segurança.
    anomalia_detectada = desvio > LIMIAR_TOLERANCIA

    # WHY: Retornamos um dicionário rico com metadados para que o operador da central
    # SCADA saiba exatamente o porquê de o alarme ter sido acionado.
    return {
        "status": "ALERTA_ANOMALIA" if anomalia_detectada else "OPERACAO_NORMAL",
        "anomalia_detectada": anomalia_detectada,
        "temperatura_esperada": round(temp_esperada, 2),
        "desvio_termico": round(desvio, 2),
        "limiar_tolerancia_configurado": LIMIAR_TOLERANCIA
    }
