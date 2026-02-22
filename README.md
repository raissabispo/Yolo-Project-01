
# 🚀 YOLOv8 - Detecção de Objetos com Python

Este projeto demonstra a utilização do YOLOv8 para detecção de objetos em imagens utilizando Python.

---

## 📌 Sobre o Projeto

O sistema utiliza um modelo pré-treinado para detectar objetos automaticamente em uma imagem e salvar o resultado com as bounding boxes desenhadas.

O modelo é capaz de identificar:

- Pessoas  
- Veículos  
- Placas de trânsito  
- Mochilas  
- E outros objetos do dataset COCO (80 classes)

---

## 🛠 Tecnologias Utilizadas

- Python 3.11
- Ultralytics (YOLOv8)
- Ambiente Virtual (venv)

---

## 📂 Estrutura do Projeto

```

Yolo-Project-01/
│
├── teste_yolo.py
├── imagem_detectada.jpg
├── README.md
└── .venv/

````

---

## 📦 Instalação

### 1️⃣ Criar ambiente virtual

```bash
python -m venv .venv
````

### 2️⃣ Ativar ambiente virtual

No Git Bash:

```bash
source .venv/Scripts/activate
```

No PowerShell:

```powershell
.venv\Scripts\activate
```

### 3️⃣ Instalar dependências

```bash
pip install ultralytics
```

---

## ▶️ Como Executar

```bash
python teste_yolo.py
```

O sistema irá:

1. Baixar automaticamente o modelo `yolov8n.pt`
2. Baixar a imagem de teste
3. Detectar objetos
4. Salvar a imagem com as detecções desenhadas

---

## 🧠 Código Principal

```python
from ultralytics import YOLO

# Carrega modelo
model = YOLO("yolov8n.pt")

# Faz detecção
results = model("https://ultralytics.com/images/bus.jpg")

# Salva imagem com desenhos
results[0].save(filename="imagem_detectada.jpg")
```

---

## 📊 Exemplo de Saída

```
4 persons, 1 bus, 1 stop sign
```

Arquivo gerado:

```
imagem_detectada.jpg
```

---

## 🔎 Como Funciona

O YOLO realiza:

* Extração de características com redes convolucionais (CNN)
* Predição de classes
* Predição de bounding boxes
* Aplicação de Non-Maximum Suppression (NMS)
* Desenho automático das caixas na imagem final

---



## 👩‍💻 Autora

Raissa Vitória Pereira Bispo
Analista e Desenvolvedora de Sistemas

