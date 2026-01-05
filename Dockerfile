FROM python:3.10-slim

# Evita buffers no stdout
ENV PYTHONUNBUFFERED=1

# Instala dependências do sistema (FFmpeg)
RUN apt-get update && \
    apt-get install -y ffmpeg && \
    rm -rf /var/lib/apt/lists/*

# Diretório de trabalho
WORKDIR /app

# Copia requirements primeiro (melhor cache)
COPY requirements.txt .

# Instala dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Copia o resto do projeto
COPY . .

# Comando de execução
CMD ["python", "main.py"]
