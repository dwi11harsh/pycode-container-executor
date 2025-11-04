# Start with a slim Python image (smaller = faster startup)
FROM python:3.11-slim

# Install security updates and basic tools
RUN apt-get update && apt-get install -y \
    && rm -rf /var/lib/apt/lists/*

# Create a non-root user for security
RUN useradd -m -u 1000 runner
USER runner
WORKDIR /home/runner

# Copy our application code
COPY --chown=runner:runner app.py .
COPY --chown=runner:runner requirements.txt .

# Install Python dependencies
RUN pip install --user -r requirements.txt

# Set the command to run when container starts
CMD ["python", "app.py"]