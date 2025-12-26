<div align="center">

# Healthcare AI Diagnostic System

**End-to-End Multi-Disease AI Diagnostic Platform — From Research Prototype (v1) to Full-Stack Clinical Platform (v2)**

[![React](https://img.shields.io/badge/React-18.2-61DAFB?style=for-the-badge&logo=react&logoColor=0F172A)](https://react.dev/)
[![Flask](https://img.shields.io/badge/Flask-Python_API-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13+-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-Keras-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)

</div>

---

## Live Demo (v2 Full-Stack Platform)

<div align="center">
  <img src="v2-fullstack-final/assets/demo.gif" alt="Healthcare AI Diagnostic System Demo" width="820" />
</div>

---

## Problem Statement

Clinicians often juggle disconnected tools when screening patients across **tabular lab indicators** (glucose, BMI, biopsy features) and **medical imaging modalities** (brain MRI, chest X-ray). Switching between fragmented pipelines slows triage, breaks longitudinal patient tracking, and complicates clinical auditing.

**Healthcare AI Diagnostic System** unifies **6 major disease detectors** inside one secure, role-based platform — tracking the complete engineering journey from an initial research-internship Flask prototype to a containerized full-stack clinical decision support application:

| Disease | Modality | Input Type |
| :--- | :--- | :--- |
| **Diabetes** | Tabular ML | Clinical / lab features |
| **Breast Cancer** | Tabular ML | Biopsy / diagnostic features |
| **Alzheimer's Disease** | Deep Learning (CNN) | Brain MRI scans |
| **Brain Tumor** | Deep Learning (CNN) | Brain MRI scans |
| **COVID-19** | Deep Learning (CNN) | Chest X-ray images |
| **Pneumonia** | Deep Learning (CNN) | Chest X-ray images |

---

## v1 → v2 Evolution

| Aspect | [`v1-flask-prototype/`](v1-flask-prototype/) | [`v2-fullstack-final/`](v2-fullstack-final/) |
| :--- | :--- | :--- |
| **Purpose** | Research internship prototype & model experiments | Production-style full-stack clinical platform |
| **Frontend** | Server-rendered HTML / CSS / JS templates | React 18, Vite, Tailwind CSS, Lucide Icons, jsPDF |
| **Backend** | Single-file Flask app (`app.py`) | Modular Flask Blueprints REST API (`api/`, `models/`, `utils/`) |
| **Model Loading** | Direct static model imports | Dynamic plug-and-play `ModelRegistry` (`model_config.json`) |
| **Database** | Stateless / local upload folder | PostgreSQL 13 + SQLAlchemy ORM (patients, diagnostics, history) |
| **Auth & Security** | Open prototype routes | JWT authentication, RBAC (Doctor / Admin), input hardening |
| **Analytics & Reporting** | Basic prediction pages & screenshots | Admin analytics dashboard, timelines, clinical notes, PDF export |
| **Deployment** | Local Python / AWS EC2 guide | Containerized Docker Compose stack (PostgreSQL + API + UI) |

---

## Internship Documentation

All original research internship deliverables are archived in [`docs/internship/`](docs/internship/):

- 📄 **[Internship Report (PDF)](docs/internship/research%20internship_rapport.pdf)** — full technical report, methodology, datasets & evaluation
- 📊 **[Presentation Deck (PPTX)](docs/internship/internship_presentation.pptx)** — defense slides and visual summary
- 📝 **[Research Document (DOCX)](docs/internship/research%20internship.docx)** — editable research manuscript

---

## Quick Start

### v2 — Full-Stack Platform (Docker Compose, Recommended)

```bash
git clone https://github.com/SkikriHassane01/Healthcare-AI-Diagnostic-System.git
cd Healthcare-AI-Diagnostic-System/v2-fullstack-final

# Configure backend environment variables
cp backend/.env.example backend/.env
# Edit backend/.env with your SECRET_KEY and PostgreSQL credentials

# Build and launch PostgreSQL, Flask API (port 8000), and React UI (port 3000)
docker compose up --build
```

### v1 — Original Flask Prototype

```bash
cd Healthcare-AI-Diagnostic-System/v1-flask-prototype

python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

> **Note on model weights:** Large binary weights (`.keras`, `.h5`, `.pkl`) are excluded or tracked as Git LFS pointers to keep the repository lightweight. See the model configuration and training notebooks in `v1-flask-prototype/Research_environment/` and `v2-fullstack-final/backend/ml_models/`.

---

## Repository Structure

```text
Healthcare-AI-Diagnostic-System/
├── docs/
│   ├── internship/
│   │   ├── internship_presentation.pptx   # Internship defense presentation
│   │   ├── research internship.docx       # Editable research manuscript
│   │   └── research internship_rapport.pdf # Final internship report (PDF)
│   ├── Development plan.md                # v2 development roadmap
│   └── Project_structer.md                # v2 architecture notes
├── v1-flask-prototype/                    # Original v1 Flask prototype & research
│   ├── Models/                            # Model LFS pointers (6 diseases)
│   ├── Research_environment/              # CNN & ML/ensemble training experiments
│   ├── ResultPhotos/                      # Prototype UI & prediction screenshots
│   ├── static/ & templates/               # Flask HTML/CSS/JS frontend
│   ├── app.py                             # Monolithic v1 Flask server
│   ├── requirements.txt
│   └── README.md
├── v2-fullstack-final/                    # Full-stack v2 React/Flask/PostgreSQL app
│   ├── assets/demo.gif                    # Animated platform showcase
│   ├── backend/                           # Modular Flask API, ModelRegistry & ORM
│   ├── frontend/                          # React 18 + Vite + Tailwind UI
│   ├── images/                            # Architecture diagram asset
│   ├── docker-compose.yml                 # Multi-service orchestration
│   └── README.md
└── README.md
```

---

## Author

**Skikri Hassane** — AI & Data Science Engineer

[![GitHub](https://img.shields.io/badge/GitHub-SkikriHassane01-181717?style=flat-square&logo=github)](https://github.com/SkikriHassane01)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Hassane_Skikri-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/hassane-skikri/)
