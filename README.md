# 🌬️ WindPredict Hub — Monitoramento Térmico de Turbinas Eólicas

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)

---


Sistema industrial desenvolvido em arquitetura de microsserviços para monitoramento em tempo real e detecção preditiva de anomalias térmicas em multiplicadoras (gearboxes) de turbinas eólicas. O projeto utiliza engenharia de software moderna para simular sensores SCADA e processar diagnósticos através de um motor analítico robusto.

---

## 🏭 Contexto Industrial e Engenharia Preditiva

Nas turbinas eólicas modernas, a multiplicadora (gearbox) é um dos componentes mais críticos e propensos a falhas. Ela é responsável por transformar a baixa rotação das pás na alta rotação exigida pelo gerador elétrico. 

O atrito interno e a carga mecânica geram calor. Monitorea-se a relação entre a **Potência Ativa Gerada** e a **Temperatura da Multiplicadora**. Quando a temperatura real ultrapassa drasticamente a curva ideal prevista para aquela faixa de potência, o sistema aciona um alerta de **Anomalia Térmica**, prevenindo falhas catastróficas, quebras de engrenagens e paradas não planejadas que custam milhares de dólares.

---

## 🏗️ Arquitetura do Sistema (Microsserviços)

O projeto foi desenhado utilizando boas práticas de DevOps, isolamento de ambientes e separação de conceitos (SoC), dividindo-se em dois serviços orquestrados via **Docker Compose**:

1. **Backend (API Analytics):** Construído com **FastAPI** e **Pydantic**. É o motor matemático do sistema. Recebe a telemetria dos sensores, aplica regras de validação física estritas e calcula desvios térmicos baseados na curva de carga.
2. **Frontend (Painel SCADA):** Desenvolvido em **Streamlit** com estilização *Glassmorphism Dark Mode*. Uma interface de alto nível que simula uma sala de comando de uma usina eólica, permitindo a manipulação dos sensores e exibição visual de alertas críticos.

---

## 🚀 Tecnologias e Ferramentas Utilizadas

* **Python 3.13:** Linguagem base de alta performance.
* **FastAPI:** Framework assíncrono para construção de APIs REST rápidas e autoducomentadas.
* **Streamlit:** Framework de dados para construção de dashboards interativos e dinâmicos.
* **Pydantic v2:** Validação de tipos e garantia de contratos de dados em tempo de execução.
* **Pytest & HTTPX:** Suite de testes automatizados unitários e de integração para validação das regras de negócio.
* **Docker & Docker Compose:** Containerização completa da infraestrutura, garantindo que o app rode idêntico em qualquer máquina.

---

## 📂 Estrutura do Projeto

```

windpredict/
├── src/
│   ├── main.py          # Entrypoint da API FastAPI
│   ├── analytics.py     # Lógica matemática e regras de detecção de anomalias
│   ├── validators.py    # Esquemas de validação de dados Pydantic
│   └── frontend.py      # Dashboard interativo em Streamlit
├── tests/
│   └── test_core.py     # Suite de testes automatizados com Pytest
├── Dockerfile           # Receita de containerização do Backend
├── Dockerfile.frontend  # Receita de containerização do Frontend
├── docker-compose.yml   # Orquestrador dos microsserviços e volumes
├── requirements.txt     # Dependências de produção do projeto
└── .gitignore           # Filtro de arquivos para versionamento

```

---

## 🐳 Como Executar a Infraestrutura
A aplicação está totalmente containerizada. Você não precisa instalar Python ou bibliotecas locais na sua máquina, apenas o Docker Desktop.

---

## 1. Clone o repositório
git clone [https://github.com/TONIRESILIENTE/windpredict.git](https://github.com/TONIRESILIENTE/windpredict.git)
cd windpredict

---

## 2. Suba o sistema completo em segundo plano
docker compose up -d

---

## 📍 Portas de Acesso no Navegador:
°  Interface Visual SCADA (Streamlit): http://127.0.0.1:8501

°  Documentação Interativa (Swagger UI): http://127.0.0.1:8000/docs

---

## 🧪 Suite de Testes
Para rodar os testes de integração e validar as regras do motor analítico localmente (requer ambiente virtual ativado):

python -m pytest

---

## 👤 Autor
Toni Almeida Muniz

° Profissional de Manutenção Elétrica Industrial, entusiasta de novas tecnologias, automação e IoT. Em constante evolução, aprendendo e desenvolvendo soluções de software que conectam o mundo físico ao digital a cada dia.

° GitHub: @TONIRESILIENTE