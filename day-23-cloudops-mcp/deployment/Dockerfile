FROM python:3.12-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY src/ ./src/
COPY benchmarks/ ./benchmarks/

# Configure Python
ENV PYTHONUNBUFFERED=1

# Start MCP server
CMD ["python", "-m", "src.server"]