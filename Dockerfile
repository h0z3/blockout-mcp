FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 POLY_HOST=0.0.0.0 PORT=8792

WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY poly_mcp.py ./

RUN useradd --create-home --uid 10001 app && chown -R app /app
USER app

EXPOSE 8792
CMD ["python", "poly_mcp.py"]
