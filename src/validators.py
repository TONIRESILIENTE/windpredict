# src/validators.py

def validar_dados_scada(dados: dict) -> dict:
    """
    Valida as leituras dos sensores SCADA de uma turbina eólica.
    Aplica limites físicos reais para evitar corrupção de dados e falhas de runtime.
    """
    # WHY: Garantir que a payload recebida é um dicionário antes de aceder às chaves.
    # Se não for, lançamos um TypeError imediatamente (Fail Fast).
    if not isinstance(dados, dict):
        raise TypeError(
            "Os dados de entrada devem ser um dicionário estruturado JSON.")

    chaves_obrigatorias = ["velocidade_vento",
                           "potencia_ativa", "temperatura_gearbox"]

    # WHY: Validação de presença. Se faltar algum sensor crítico, a análise é impossível.
    for chave in chaves_obrigatorias:
        if chave not in dados:
            raise ValueError(f"Métrica obrigatória ausente: {chave}")

    # Extração dos valores para validação numérica
    vento = dados["velocidade_vento"]
    potencia = dados["potencia_ativa"]
    gearbox = dados["temperatura_gearbox"]

    # WHY: Garantir que os dados dos sensores são estritamente numéricos (int ou float).
    # Previne que strings maliciosas ou valores nulos (None) passem para os cálculos matemáticos.
    for nome, valor in [("velocidade_vento", vento), ("potencia_ativa", potencia), ("temperatura_gearbox", gearbox)]:
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError(
                f"O valor de '{nome}' deve ser estritamente numérico.")

    # ─────────────────────────────────────────────────────────────
    # REGRAS DE NEGÓCIO: Limites Físicos das Turbinas Eólicas
    # ─────────────────────────────────────────────────────────────

    # WHY: O vento não pode ser negativo. O limite superior de 75 m/s (270 km/h)
    # representa o limite extremo de furacões onde a turbina já teria sido destruída ou travada.
    if vento < 0.0 or vento > 75.0:
        raise ValueError(
            f"Velocidade do vento fora dos limites físicos plausíveis: {vento} m/s")

    # WHY: A potência não pode ser negativa (a turbina produz energia, não consome da rede de forma massiva).
    # Definimos um limite superior padrão de 5000 kW (5MW) para turbinas comerciais comuns.
    if potencia < 0.0 or potencia > 5000.0:
        raise ValueError(
            f"Potência ativa fora dos limites operacionais: {potencia} kW")

    # WHY: O zero absoluto (-273.15) é o limite físico térmico. Um limite superior de 150°C
    # indica que os rolamentos/óleos da gearbox já derreteram ou estão em fogo, sendo um dado inválido para análise normal.
    if gearbox < -40.0 or gearbox > 150.0:
        raise ValueError(
            f"Temperatura da Gearbox fora dos limites de segurança do ativo: {gearbox} °C")

    # Se passar em todas as barreiras de segurança, retorna os dados limpos
    return dados
