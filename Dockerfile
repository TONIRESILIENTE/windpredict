# WHY: Usamos uma imagem oficial do Python baseada numa versão Linux leve (slim).
# Isso garante que o nosso contêiner seja pequeno, rápido e seguro contra vulnerabilidades.
FROM python:3.13-slim

# WHY: Define a pasta principal onde tudo vai acontecer dentro do contêiner.
WORKDIR /app

# WHY: Copiamos primeiro APENAS o requirements.txt. 
# O Docker armazena as camadas em cache. Se o código mudar, mas os pacotes não, 
# o Docker pula esta instalação demorada nas próximas vezes! (Boas práticas de CI/CD).
COPY requirements.txt .

# WHY: Instala as dependências dentro do contêiner sem salvar a cache do pip, 
# mantendo a imagem final o mais leve possível.
RUN pip install --no-cache-dir -r requirements.txt

# WHY: Copia todo o resto do nosso código local para dentro da pasta /app do contêiner.
COPY . .

# WHY: Informa ao Docker que este contêiner vai escutar na porta 8000.
EXPOSE 8000

# WHY: O comando definitivo que será executado quando o contêiner nascer.
# Usamos 0.0.0.0 para que a API aceite conexões vindas de fora do contêiner.
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]