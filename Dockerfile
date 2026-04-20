FROM python:3.9-slim
WORKDIR /app
COPY . .
# Instalamos requests para el generador y flask para la web
RUN pip install flask requests