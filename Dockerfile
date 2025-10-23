# Use the official Python image from Docker Hub
FROM python:3.10-slim

# Set the working directory inside the container
WORKDIR /app

# Copy all project files from your local folder to the container
COPY . /app

# Install all dependencies listed in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Expose port 5000 (Flask runs on this by default)
EXPOSE 5000

# Command to run your Flask app
CMD ["python", "app.py"]