# Small Debian-based image with Python preinstalled.
FROM python:3.12-slim

WORKDIR /app

COPY receiver.py .

# Documents the listening port; it does not publish it.
EXPOSE 8080

CMD ["python3", "receiver.py"]
