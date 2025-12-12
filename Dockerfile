# Use Python 3.11 slim image as base
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY bot.py .
COPY photo.png .

# Create directory for database (will be created if needed)
# The database file will be created at runtime

# Set environment variables (can be overridden at runtime)
ENV PYTHONUNBUFFERED=1

# Run the bot
CMD ["python", "bot.py"]

