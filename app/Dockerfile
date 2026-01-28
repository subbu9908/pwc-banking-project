# --- Stage 1: Build (The "Heavy" Image) ---
FROM python:3.9-slim as builder
WORKDIR /app
COPY requirements.txt .
# Install dependencies into a specific folder to copy later
RUN pip install --user -r requirements.txt

# --- Stage 2: Runtime (The "Light" Image) ---
FROM python:3.9-alpine
WORKDIR /app
# Copy only the installed dependencies from Stage 1 (Reduces size)
COPY --from=builder /root/.local /root/.local
COPY . .

# Update PATH to include user installed packages
ENV PATH=/root/.local/bin:$PATH

# Expose the internal container port
EXPOSE 5000

# Start the application
CMD ["python", "app.py"]
