# Use Python 3.11 slim image as base
FROM python:3.11-slim

# Set working directory in container
WORKDIR /app

# Copy application files
COPY server.py .
COPY index.html .

# Install required Python packages
RUN pip install --no-cache-dir \
    flask==3.1.2 \
    flask-cors==6.0.2 \
    user-agents==2.2.0

# Expose port 5000
EXPOSE 5000

# Run the Flask application
CMD ["python", "server.py"]
