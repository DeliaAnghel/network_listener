# Small Debian-based image with Python preinstalled.
FROM python:3.12-slim

WORKDIR /app

COPY sender.py .

# Show Python output in the container logs immediately
ENV PYTHONUNBUFFERED=1
# Default destination: the receiver service on the Docker network.
ENV TARGET_URL=http://receiver:8080

CMD ["python3", "sender.py"]
