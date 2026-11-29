FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
COPY app.py library.py ./
USER 10001:10001
EXPOSE 8000
CMD ["python", "app.py"]
