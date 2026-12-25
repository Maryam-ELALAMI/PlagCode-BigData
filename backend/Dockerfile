FROM python:3.9-slim

WORKDIR /app

# Install dependencies in an isolated Python environment.
RUN python -m venv /opt/venv
ENV VIRTUAL_ENV=/opt/venv
ENV PATH="/opt/venv/bin:$PATH"
COPY requirements.txt /app/requirements.txt
RUN python -m pip install --no-cache-dir -r /app/requirements.txt

# Copy code
COPY . .

# Create uploads directory (kept for backward compatibility; runtime storage is MinIO)
RUN mkdir -p uploads

# Expose port (internal)
EXPOSE 8000

# Run the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
