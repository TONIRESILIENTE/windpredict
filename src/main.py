# src/main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.validators import validar_dados_scada
from src.analytics import avaliar_eficiencia_termica

# Instanciar a aplicação FastAPI (O nosso restaurante web)
app = FastAPI(
    title="WindPredict API",
    description="API industrial para detecção em tempo real de anomalias térmicas em turbinas eólicas."
)

# WHY: O Pydantic BaseModel define o "contrato" de entrada.
# Garante que qualquer cliente envie exatamente este formato de JSON.


class PayloadSCADA(BaseModel):
    velocidade_vento: float
    potencia_ativa: float
    temperatura_gearbox: float

# Endpoint de Verificação de Saúde (Healthcheck)
# WHY: É uma excelente prática de mercado para sistemas de monitorização (como Docker/Kubernetes)
# saberem se a nossa API está online e viva.


@app.get("/health")
def verificar_saude():
    return {"status": "healthy", "database": "online"}

# Endpoint Principal de Diagnóstico
# WHY: Usamos POST porque o cliente está a enviar dados (payload) para processamento.


@app.post("/api/v1/diagnostico")
def processar_diagnostico(dados: PayloadSCADA):
    try:
        # 1. Converter o modelo Pydantic num dicionário Python puro
        dados_dict = dados.model_dump()

        # 2. Passar pela nossa primeira barreira de segurança (Validação física)
        dados_validados = validar_dados_scada(dados_dict)

        # 3. Executar o motor matemático se os dados forem válidos
        resultado_diagnostico = avaliar_eficiencia_termica(dados_validados)

        # 4. Retornar a payload de resposta rica para a central SCADA
        return {
            "turbina_dados_recebidos": dados_validados,
            "analise": resultado_diagnostico
        }

    except (ValueError, TypeError) as erro:
        # WHY: Se as nossas camadas internas dispararem um erro de validação,
        # capturamos o erro e respondemos com HTTP 400 (Bad Request) em vez de deixar a API crashar (HTTP 500).
        raise HTTPException(status_code=400, detail=str(erro))
