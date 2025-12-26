> **← [Back to main repository README](../README.md)** · Looking for the original research & Flask prototype? See [`v1-flask-prototype/`](../v1-flask-prototype/) and the [internship docs](../docs/internship/).

<div align="center">

# Healthcare AI Diagnostic System

**Full-Stack Multi-Disease Clinical Decision Support Platform Powered by Modular ML/DL Pipelines, React & Flask**

[![React](https://img.shields.io/badge/React-18.2-61DAFB?style=for-the-badge&logo=react&logoColor=0F172A)](https://react.dev/)
[![Vite](https://img.shields.io/badge/Vite-4.5-646CFF?style=for-the-badge&logo=vite&logoColor=white)](https://vitejs.dev/)
[![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-3.3-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)](https://tailwindcss.com/)
[![Flask](https://img.shields.io/badge/Flask-Python_API-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13+-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

</div>

---

## Live Demo

<div align="center">
  <img src="assets/demo.gif" alt="Healthcare AI Diagnostic System Demo" width="800" />
</div>

---

## Problem Statement

Clinicians often juggle fragmented tools when screening patients across disparate tabular lab indicators (glucose, BMI, biopsy features) and medical imaging modalities (MRI, Chest X-ray). Switching between disconnected diagnostic pipelines slows triage, breaks longitudinal patient tracking, and makes auditability difficult.

**HealthAI** unifies multi-modal AI diagnostic models—covering **Diabetes**, **Breast Cancer**, **Alzheimer's**, **Brain Tumor**, **COVID-19**, and **Pneumonia**—inside one secure, role-based clinical platform with end-to-end patient record management, clinician confirmation notes, PDF reporting, and real-time administrative analytics.

---

## System Architecture

```mermaid
flowchart TB
    subgraph Client["React + Vite + Tailwind Frontend"]
        UI["Clinical Dashboard & Assessment UI"]
        AdminUI["Admin Analytics & User Management"]
    end

    subgraph API["Flask REST API & Security Layer"]
        Auth["JWT Auth & RBAC Middleware"]
        Patients["Patient Profile & History API"]
        Diag["Multi-Modal Diagnostics API"]
        Admin["Admin Metrics & Trend API"]
    end

    subgraph ML["Dynamic Model Registry"]
        Reg["model_registry.py + model_config.json"]
        Tab["Tabular Models (Diabetes, Breast Cancer)"]
        Img["Vision Models (Alzheimer MRI, Brain Tumor, X-Ray)"]
    end

    subgraph Storage["Persistence Layer"]
        PG[("PostgreSQL (SQLAlchemy)")]
        Uploads[("Diagnostic Image Store")]
    end

    UI -->|REST + JWT| Auth
    AdminUI -->|REST + JWT| Auth
    Auth --> Patients
    Auth --> Diag
    Auth --> Admin
    Diag --> Reg
    Reg --> Tab
    Reg --> Img
    Patients --> PG
    Diag --> PG
    Diag --> Uploads
    Admin --> PG
```

<details>
<summary>View High-Level Architecture Diagram Asset</summary>
<p align="center">
  <img src="images/healthcare-ai-system.png" alt="Healthcare AI High-Level System Architecture" width="760" />
</p>
</details>

---

## Key Features

- **Dynamic Plug-and-Play Model Registry**: Dynamically discovers and loads enabled diagnostic connectors from `backend/ml_models/model_config.json` without hardcoding routes per model.
- **Multi-Modal Clinical Diagnostics**:
  - **Tabular Inference**: Structured risk assessment with confidence scores, probability breakdowns, and feature importance / risk factors (Diabetes, Breast Cancer).
  - **Medical Image Inference**: Secure upload pipeline (`PNG`, `JPG`, `TIFF`, `DICOM`) for MRI & radiological classification (Alzheimer's, Brain Tumor, COVID-19, Pneumonia).
- **Patient Profile & Longitudinal History**: Full CRUD patient directory with search, pagination, soft/permanent archiving, chronological diagnostic timelines, and doctor clinical confirmation notes.
- **Role-Based Access Control (RBAC)**: JWT-authenticated sessions separating standard **Doctor** workflows from **Admin** system oversight.
- **Admin Analytics Dashboard**: Monitors user registration trends (week / month / year), diagnostic volume by disease category, and patient demographic analytics.
- **Dark / Light Adaptive Clinical UI**: Responsive Tailwind interface with jsPDF export support and containerized Docker Compose deployment.

---

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | React 18, Vite, React Router 7, Tailwind CSS, Lucide Icons, Axios, jsPDF |
| **Backend API** | Python, Flask Blueprints, SQLAlchemy ORM, PyJWT, Werkzeug Security |
| **ML / AI Inference** | Dynamic Model Registry (`scikit-learn`, `TensorFlow / Keras`, `NumPy`, `Pillow`) |
| **Database & Infra** | PostgreSQL 13, Docker & Docker Compose, Rotating File Logger |

---

## Quick Start

### Option 1: Docker Compose (Recommended)

```bash
# 1. Clone the repository
git clone https://github.com/SkikriHassane01/Healthcare-AI-Diagnostic-System.git
cd Healthcare-AI-Diagnostic-System

# 2. Configure backend environment variables
cp backend/.env.example backend/.env
# Edit backend/.env with your SECRET_KEY and PostgreSQL credentials

# 3. Build and launch PostgreSQL, Flask API (port 8000), and React UI (port 3000)
docker compose up --build
```

### Option 2: Local Development

```bash
# Backend (Flask API on http://localhost:8000)
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python initialize_db.py
python app.py

# Frontend (Vite Dev Server on http://localhost:3000)
cd ../frontend
npm install
npm run dev
```

---

## Project Structure

```text
Healthcare-AI-Diagnostic-System/
├── assets/
│   └── demo.gif                  # Animated showcase loop
├── backend/
│   ├── app.py                    # Flask app factory, CORS & request middleware
│   ├── config.py                 # Environment-driven configuration
│   ├── .env.example              # Backend environment template
│   ├── initialize_db.py          # Database bootstrap script
│   ├── api/                      # Auth, Patients, Diagnostics & Admin blueprints
│   ├── ml_models/                # Dynamic ModelRegistry & disease model connectors
│   ├── models/                   # SQLAlchemy User, Patient & Diagnostic models
│   └── utils/                    # DB setup, JWT/RBAC security & rotating logger
├── frontend/
│   ├── src/
│   │   ├── components/           # Reusable clinical cards, modals & charts
│   │   ├── context/              # Auth & theme context providers
│   │   ├── pages/                # Landing, Dashboard, Assessments & Admin views
│   │   └── services/             # Axios API client layer
│   └── vite.config.js
├── images/
│   └── healthcare-ai-system.png  # System architecture diagram
└── docker-compose.yml
```

---

## Author

**Skikri Hassane** — AI & Data Science Engineer

[![GitHub](https://img.shields.io/badge/GitHub-SkikriHassane01-181717?style=flat-square&logo=github)](https://github.com/SkikriHassane01)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Hassane_Skikri-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/hassane-skikri/)
