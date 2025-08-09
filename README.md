# 🔮 LLM Mock Server

A simple, Dockerized mock server that mimics an LLM API — perfect for testing your LLM Proxy platforms, latency/cost monitoring tools, or even full-scale apps **without using real tokens or hitting OpenAI**.

---

## 🚀 Features

- ⚡ Simulates OpenAI-compatible `/v1/chat/completions` endpoint
- 🐳 Dockerized for fast setup
- 🧪 Safe testing without cost or rate limits
- 🛠️ Easily customizable response logic

---

## 📦 Repo & Image

- GitHub: [github.com/your-username/llm-mock-server](https://github.com/anuragsahu/llm-mock-server)

---

## 🛠️ Requirements

- Docker
- Docker Compose

---

## ⚙️ Quick Start (Under 1 Minute)

```bash
# Clone the repo
git clone https://github.com/anuragsahu/llm-mock-server.git
cd llm-mock-server

# Run using Docker Compose
docker-compose up --build
