FROM python:3.12-slim
WORKDIR /app
COPY . /app
ENV PYTHONPATH=/app/services/api
EXPOSE 8000
CMD ["python", "services/api/app.py"]
