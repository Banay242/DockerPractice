FROM python:3.9-slim
WORKDIR /app
RUN pip install paho-mqtt
COPY sensor_sim.py .
CMD ["python", "sensor_sim.py"]