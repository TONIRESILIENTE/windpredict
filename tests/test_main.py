# tests/test_main.py
from fastapi.testclient import TestClient
from src.main import app

# Criar o cliente de simulação de testes
client = TestClient(app)


def test_endpoint_health_deve_retornar_200():
    resposta = client.get("/health")
    assert resposta.status_code == 200
    assert resposta.json() == {"status": "healthy", "database": "online"}


def test_endpoint_diagnostico_com_dados_validos():
    payload_normal = {
        "velocidade_vento": 12.0,
        "potencia_ativa": 1000.0,
        "temperatura_gearbox": 55.0
    }

    # Simular o envio de um pedido HTTP POST real para a nossa API
    resposta = client.post("/api/v1/diagnostico", json=payload_normal)

    assert resposta.status_code == 200
    dados_resposta = resposta.json()
    assert dados_resposta["analise"]["status"] == "OPERACAO_NORMAL"


def test_endpoint_deve_retornar_400_se_dados_forem_invalidos():
    payload_errada = {
        "velocidade_vento": -5.0,  # Vento negativo violará o validador
        "potencia_ativa": 1000.0,
        "temperatura_gearbox": 55.0
    }

    resposta = client.post("/api/v1/diagnostico", json=payload_errada)

    # O sistema deve responder com erro de requisição (400) e não tombar
    assert resposta.status_code == 400
    assert "Velocidade do vento fora dos limites" in resposta.json()["detail"]
