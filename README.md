# AegisAI
### Adaptive Explainable AI-Based Network Intrusion Detection and Unknown Threat Identification System

AegisAI is a research-oriented network intrusion detection platform designed to identify known malicious network activity, investigate potentially unseen attack patterns, explain model predictions, and monitor changes in network traffic over time.

The project combines supervised machine learning, anomaly detection, explainable AI, and network traffic monitoring in a unified system.

> **Research focus:** Evaluating whether a hybrid approach combining a supervised classifier with a benign-only anomaly detector can improve detection of previously unseen attack families under a controlled false-positive rate.

---

## 1. Objectives

- Detect benign and malicious network traffic using flow-based features.
- Classify known attack categories using supervised machine learning.
- Identify potentially unseen attack families using anomaly detection.
- Combine supervised and anomaly-detection outputs through a calibrated hybrid decision system.
- Explain model predictions and anomaly scores.
- Support CSV dataset uploads and network traffic replay.
- Develop authorized live network monitoring.
- Monitor data and model drift.
- Maintain reproducible experiments and model versions.

## 2. Research Question

**At the same 1% false-positive rate, does adding a benign-only Autoencoder to a tree-based classifier improve the detection of attack families excluded from supervised training?**

### Planned model comparisons

| Model | Purpose |
|---|---|
| Random Forest | Supervised baseline |
| Benign-only Autoencoder | Anomaly-detection baseline |
| Random Forest + Autoencoder | Proposed hybrid approach |
| XGBoost / LightGBM | Additional supervised comparisons |

The results will be evaluated experimentally. No improvement is assumed in advance.

## 3. Core Features

1. **Dataset ingestion:** Upload and validate network-flow CSV datasets.
2. **Preprocessing:** Handle missing values, invalid values, duplicate records, and feature transformations.
3. **Intrusion detection:** Classify benign and known malicious traffic.
4. **Unknown threat identification:** Identify anomalous traffic that differs from learned benign patterns.
5. **Hybrid decision engine:** Combine classifier predictions and anomaly scores.
6. **Explainability:** Provide feature-level explanations for model decisions.
7. **Alert management:** Display, categorize, and investigate suspicious traffic.
8. **Traffic monitoring:** Support offline replay and authorized live monitoring.
9. **Drift monitoring:** Track changes in incoming traffic distributions and model behavior.
10. **Model lifecycle:** Track model versions and support validation and rollback.

## 4. Technology Stack

| Component | Technologies |
|---|---|
| Frontend | React, Tailwind CSS, Recharts |
| Backend | Python, FastAPI |
| Data processing | Pandas, NumPy |
| Machine learning | Scikit-learn, Random Forest, XGBoost, LightGBM |
| Deep learning | PyTorch |
| Explainability | SHAP |
| Drift detection | River, ADWIN |
| Network monitoring | Zeek, PCAP replay, flow feature extraction |
| Database | PostgreSQL |
| Background processing | Redis |
| Experiment tracking | MLflow |
| Deployment | Docker, Docker Compose |
| Version control | Git, GitHub |

## 5. Research Datasets

### Primary dataset
- CIC-IDS2017 — use the corrected dataset release where applicable.

### External evaluation dataset
- CSE-CIC-IDS2018 — use the corrected release where applicable.

Dataset quality, feature consistency, label reliability, and potential leakage will be examined before model training.

**Dataset sources:**
- [CIC-IDS2017](https://www.unb.ca/cic/datasets/ids-2017.html)
- [Corrected CIC-IDS2017 resources](https://intrusion-detection.distrinet-research.be/WTMC2021/tools_datasets.html)
- [Corrected CIC-IDS2018 research resources](https://intrusion-detection.distrinet-research.be/CNS2022/index.html)

Dataset files and network captures will not be committed to this repository.

## 6. Research Methodology

The planned evaluation includes:

- Data quality assessment and leakage auditing.
- Baseline supervised classification.
- Benign-only anomaly detection.
- Hybrid model development.
- Leave-One-Attack-Family-Out (LOAO) evaluation.
- Threshold calibration using validation data.
- Comparison at a fixed 1% false-positive rate.
- Attack-family-specific detection analysis.
- Temporal and external-dataset evaluation.
- Evaluation across multiple random seeds.
- Error analysis and explainability.

The research will distinguish unseen attack-family detection from actual zero-day exploit detection. The latter is not claimed by this project.

## 7. Repository Structure

```text
AegisAI/
├── research/              # Literature review and methodology
├── data/                  # Dataset storage and processing stages
├── notebooks/             # Exploration and experiments
├── src/                   # ML and research implementation
├── backend/               # FastAPI application
├── frontend/              # React dashboard
├── network_monitoring/    # Zeek, replay and feature adapters
├── experiments/           # Experiment configurations and logs
├── models/                # Model artifacts and registry
├── results/               # Figures, tables and reports
├── paper/                 # Research paper and references
├── docs/                  # Architecture and technical documentation
├── .gitignore
├── README.md
└── requirements.txt
```

## 8. Getting Started

### Prerequisites

- Python 3.11 or later (use a compatible, tested environment).
- Git.
- Node.js and npm (for the frontend).
- Docker Desktop (for containerized services).

### Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd AegisAI
```

### Create a Python virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies once the initial requirements file has been established:

```bash
pip install -r requirements.txt
```

## 9. Git Collaboration Workflow

The project uses a branch-based workflow:

| Branch | Purpose |
|---|---|
| `main` | Stable and tested versions |
| `develop` | Integrated development |
| `feature/*` | Individual features and research tasks |

Example:

```bash
git checkout develop
git pull origin develop
git checkout -b feature/dataset-exploration
```

After implementing and testing a change:

```bash
git add .
git commit -m "feat: add initial dataset exploration"
git push -u origin feature/dataset-exploration
```

Open a Pull Request into `develop`. Review and test changes before merging. Do not push directly to `main`.

### Commit message conventions

- `feat:` New functionality
- `fix:` Bug fixes
- `research:` Research experiments and analysis
- `experiment:` Model experiments
- `docs:` Documentation
- `test:` Tests and validation
- `refactor:` Code restructuring

## 10. Responsible Use

AegisAI is intended for research, education, and authorized network monitoring.

- Only monitor networks for which permission has been granted.
- Do not commit sensitive packet captures, credentials, or private traffic data.
- Treat automated threat predictions as indicators requiring investigation, not definitive proof of malicious activity.
- Document dataset provenance, preprocessing, and evaluation procedures.

## 11. Project Status

**Current stage:** Initial repository setup and research foundation.

Planned development sequence:

1. Repository and research setup.
2. Dataset exploration and validation.
3. Baseline supervised models.
4. Autoencoder and hybrid model.
5. Research evaluation and analysis.
6. Backend and database.
7. Frontend dashboard.
8. Network replay and authorized live monitoring.
9. Drift monitoring and model lifecycle.
10. Final testing and research paper preparation.

---

**AegisAI — Researching more reliable and explainable network intrusion detection.**