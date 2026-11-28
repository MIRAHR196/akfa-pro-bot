# 🪟 Akfa Pro Bot

> An automated Telegram bot for local window and door businesses in Tashkent, built with modern Python backend principles. Designed to streamline pricing calculations and client consultations.

---

## 🚀 About the Project

**Akfa Pro Bot** is engineered to bridge the gap between local manufacturing businesses (window/door installation and estimation) and digital automation. Instead of manual phone calls and complex spreadsheets, customers can interact with a clean Telegram bot to select window types, colors (e.g., standard vs. yodviy), opening mechanisms, and dimensions (e.g., $2m \times 1.5m$) to get instant pricing estimates.

This project is being developed publicly as part of a **"Build in Public"** initiative on LinkedIn and GitHub, showcasing iterative backend engineering from raw procedural logic to robust architectures.

---

## 🛠️ Tech Stack & Architecture Evolution

The project follows a strict, phased engineering roadmap to ensure maintainability and clean code:

* **Phase 1 (Current):** Clean, procedural Python + `aiogram` (rapid core logic prototyping).
* **Phase 2:** Refactoring into Object-Oriented Programming (OOP) with clean architecture patterns.
* **Phase 3:** Integrating FastAPI for high-performance external webhooks and microservices.
* **Phase 4:** Connecting PostgreSQL for persistent user session storage and price logs.

---

## 📂 Project Structure

```text
akfa-pro-bot/
│
├── .github/workflows/   # CI/CD pipelines (upcoming)
├── .vscode/             # Editor workspace settings
├── bot.py               # Main bot entry point & handlers
├── .env.example         # Environment variables template
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
