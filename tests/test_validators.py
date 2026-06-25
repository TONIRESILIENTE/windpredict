# tests/test_validators.py
import pytest
from src.validators import validar_dados_scada


def test_deve_aceitar_dados_scada_validos():
    # Arrange (Preparar os dados normais de operação)
    dados_normais = {
        "velocidade_vento": 12.5,
        "potencia_ativa": 1500.0,
        "temperatura_gearbox": 65.2
    }

    # Act (Executar a validação)
    resultado = validar_dados_scada(dados_normais)

    # Assert (Verificar se correu tudo bem)
    assert resultado == dados_normais


def test_deve_rejeitar_velocidade_do_vento_negativa():
    dados_corrompidos = {
        "velocidade_vento": -1.5,  # Impossível físico
        "potencia_ativa": 1200.0,
        "temperatura_gearbox": 55.0
    }

    # O pytest valida se a exceção correta (ValueError) foi disparada
    with pytest.raises(ValueError, match="Velocidade do vento fora dos limites"):
        validar_dados_scada(dados_corrompidos)


def test_deve_rejeitar_tipo_de_dado_invalido_string():
    dados_ataque = {
        # String em vez de float (Injeção em potencial)
        "velocidade_vento": "12.5",
        "potencia_ativa": 1500.0,
        "temperatura_gearbox": 65.2
    }

    with pytest.raises(TypeError, match="deve ser estritamente numérico"):
        validar_dados_scada(dados_ataque)
