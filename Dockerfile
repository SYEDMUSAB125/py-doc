# Use Python 3.11 slim image as base
FROM python:3.11-slim

# Set working directory in container
WORKDIR /app

# Create static folder for frontend
RUN mkdir -p /app/static

# Copy application files
COPY server.py .
COPY index.html ./static/
COPY requirements.txt .

# Install required Python packages
RUN pip install  -r requirements.txt

# Expose port 5000 (backend API + frontend server)
EXPOSE 5000

# Run the Flask application
CMD ["python", "server.py"]
