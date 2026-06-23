# QwenPulse AI: Production-Ready Local LLM Pipeline

A highly optimized, local AI chat application leveraging cutting-edge open-source models running entirely on Apple Silicon. This project demonstrates a production-grade AI engineering workflow, utilizing a high-performance local inference engine coupled with a reactive, streaming user interface.

![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![Streamlit](https://img.shields.io/badge/frontend-Streamlit-FF4B4B.svg)
![Ollama](https://img.shields.io/badge/inference-Ollama-000000.svg)
![Hardware](https://img.shields.io/badge/hardware-Apple%20M4-orange.svg)

---

## 🏗️ Architecture Topology

This project is built using a decoupled client-server topology that mirrors enterprise cloud deployment strategies (such as vLLM + Docker clusters).

## 📝 Attribution & Engineering Scope

* **UI Layer:** The `app.py` frontend utilizes a standardized, boilerplate Streamlit chat interface pattern. No claim is made to the invention or unique design of the UI wrapper components.
* **Engineering Focus:** The core technical contribution of this repository lies in the architecture orchestration—specifically configuring the local `qwen3.5:9b` model context window, optimizing token throughput via native Apple Silicon hardware layers, and establishing the REST API bridge between the decoupled presentation and inference environments.

## ⚡ Tech Stack

* **Frontend:** Streamlit (Python-based reactive UI framework with token-streaming capabilities)
* **Inference Engine:** Ollama CLI (Local serving layer managing KV caching and batching)
* **Model LLM:** Qwen 3.5 9B (Advanced hybrid Gated Delta Network model optimized for complex reasoning)
* **Compute Environment:** Apple Silicon M4 Architecture (Shared Unified Memory)

---

## 🚀 Getting Started

### 1. Prerequisites & Engine Setup
Ensure you have [Ollama](https://ollama.com) installed on your Mac. Download and initialize the model via your terminal:

```bash
# Pull and boot the Qwen 3.5 9B parameter model
ollama run qwen3.5:9b

