from ultralytics import YOLO

# Carrega modelo
model = YOLO("yolov8n.pt")

# Faz detecção
results = model("https://ultralytics.com/images/bus.jpg")

# Salva imagem com desenhos
results[0].save(filename="imagem_detectada.jpg")