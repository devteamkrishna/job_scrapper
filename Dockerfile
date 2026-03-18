FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# default streamlit ke liye (postcraft)
CMD ["streamlit", "run", "auto_post_n8n.py", "--server.port=8502", "--server.address=0.0.0.0"]
