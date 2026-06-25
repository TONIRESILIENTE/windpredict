# tests/test_analytics.py
from src.analytics import avaliar_eficiencia_termica


def test_deve_retornar_status_normal_quando_temperatura_dentro_do_esperado():
    # Arrange: Turbina a gerar muita energia (1500 kW).
    # Temp esperada: 40 + (1500 * 0.02) = 70°C.
    # Temp real de 72°C está super perto do esperado (Desvio de +2°C, abaixo do limite de 15°C).
    dados_scada = {
        "velocidade_vento": 14.0,
        "potencia_ativa": 1500.0,
        "temperatura_gearbox": 72.0
    }

    # Act
    analise = avaliar_eficiencia_termica(dados_scada)

    # Assert
    assert analise["anomalia_detectada"] is False
    assert analise["status"] == "OPERACAO_NORMAL"
    assert analise["temperatura_esperada"] == 70.0
    assert analise["desvio_termico"] == 2.0


def test_deve_detectar_anomalia_quando_gearbox_superaquecer_sem_carga():
    # Arrange: Turbina quase parada (apenas 100 kW de potência).
    # Temp esperada: 40 + (100 * 0.02) = 42°C.
    # Temp real medida é 65°C! Desvio de +23°C (Muito acima do limite de 15°C).
    dados_falha = {
        "velocidade_vento": 4.5,
        "potencia_ativa": 100.0,
        "temperatura_gearbox": 65.0
    }

    # Act
    analise = avaliar_eficiencia_termica(dados_falha)

    # Assert
    assert analise["anomalia_detectada"] is True
    assert analise["status"] == "ALERTA_ANOMALIA"
    assert analise["desvio_termico"] == 23.0


def test_caso_de_borda_turbina_desligada_em_condicoes_ideais():
    # Arrange: Turbina completamente parada (0 kW, vento zero).
    # Temp esperada: 40 + (0 * 0.02) = 40°C. Temp real cravada em 40°C.
    dados_parada = {
        "velocidade_vento": 0.0,
        "potencia_ativa": 0.0,
        "temperatura_gearbox": 40.0
    }

    # Act
    analise = avaliar_eficiencia_termica(dados_parada)

    # Assert
    assert analise["anomalia_detectada"] is False
    assert analise["desvio_termico"] == 0.0
