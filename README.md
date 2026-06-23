# QwenPulse-AI

A decoupled, full-stack local generative AI application featuring a highly interactive chat interface powered by local inference.

This project serves as an architectural implementation blueprint, mirroring enterprise-grade AI deployment patterns while remaining lightweight and fully local.

<img width="800" height="473" alt="ezgif com-video-to-gif-converter-2" src="https://github.com/user-attachments/assets/b50c7293-8c2f-4aed-ace7-d71c82c8d0b4" />


---

## 🏗️ System Architecture

The application implements a **decoupled architectural pattern**, separating presentation, routing, inference, and compute layers.

```text
+---------------------------+
|  Presentation Layer       |
|  (Streamlit Frontend)     |
+---------------------------+
            |
            | Asynchronous HTTP Requests
            v
+---------------------------+
|  REST API Gateway         |
|  (OpenAI-Compatible Spec) |
+---------------------------+
            |
            | Internal Model Routing
            v
+---------------------------+
|  Inference Serving Engine |
|  (Ollama Orchestration)   |
+---------------------------+
            |
            | Hardware Acceleration
            v
+---------------------------+
|  Compute Environment      |
|  (Apple Silicon M4 Core)  |
+---------------------------+
```

### Components

1. **Presentation Layer (Streamlit)**  
   A reactive Python interface that manages chat interactions and real-time token streaming.

2. **REST API Gateway**  
   Standardized routing utilizing the OpenAI-compatible API specification.

3. **Inference Serving Engine (Ollama)**  
   A lightweight background service managing local model execution and orchestration.

4. **Compute Layer (Apple Silicon)**  
   Optimized for unified memory architecture and Metal acceleration.

---

## ⚡ Tech Stack

- **Frontend UI:** Streamlit (Reactive Python-based UI with active token streaming)
- **Inference Engine:** Ollama CLI (Local model hosting and request orchestration)
- **Model Architecture:** Qwen 3.5 9B
- **Target Hardware:** Apple Silicon M4 Architecture (Unified Memory + Metal Acceleration)

---

# 🚀 Getting Started & Deployment

## 1. Prerequisites & Engine Initialization

Ensure you have [Ollama](https://ollama.com) installed on your system.

Pull and initialize the model:

```bash
ollama run qwen3.5:9b
```

---

## 2. Application Installation & Dependencies

Clone the repository:

```bash
git clone https://github.com/nerdsuryansh/QwenPulse-AI.git
```

Navigate to the project directory:

```bash
cd QwenPulse-AI
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install required dependencies:

```bash
pip install -r requirements.txt
```

---

## 3. Launching the Local Frontend Gateway

Start the Streamlit application:

```bash
streamlit run src/app.py
```

Once launched, open:

```text
http://localhost:8501
```

in your browser to interact with the application.

---

## 📁 Project Structure

```text
QwenPulse-AI/
├── .gitignore          # Prevents tracking of environments and cache
├── README.md           # System documentation and deployment guide
├── requirements.txt    # Project dependency configuration
└── src/
    └── app.py          # Streamlit application and API connection logic
```

---

## 🛡️ License

This project is open-source and available under the **MIT License**.
