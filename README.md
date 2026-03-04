# XAI-IDS: Explainable AI-Powered Network Intrusion Detection

[![Python 3.9](https://img.shields.io/badge/Python-3.9-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Accuracy](https://img.shields.io/badge/Accuracy-99.88%25-green.svg)](#performance-results)


XAI-IDS is a robust, explainable AI-powered framework designed to identify and neutralize network intrusions in real-time. By leveraging specialized preprocessing and high-performance Random Forest classification, the system achieves industry-leading accuracy on modern network traffic datasets.

---

## 📖 Overview
With the increasing sophistication of cyberattacks, maintaining a reliable and adaptable Intrusion Detection System (IDS) is critical. XAI-IDS implements a high-precision pipeline using the Random Forest algorithm combined with SHAP (SHapley Additive exPlanations) for unparalleled model transparency. The system integrates Scapy for active, real-time packet processing and threat mitigation.

## 🚀 Key Features
- **High Performance**: 99.88% accuracy on CICIDS-2017.
- **Explainable AI**: Integrated SHAP analysis for transparent decision-making.
- **Real-Time Detection**: Scapy-based sniffer for live network monitoring.
- **Optimized Feature Set**: Focused on 15 high-impact features identified through research.
- **Robust Preprocessing**: IQR-based outlier removal and label consolidation.

---

## 🏗️ Project Structure
```text
XAI-IDS/
├── src/
│   ├── preprocessing.py    # IQR cleaning, Scaling, Label consolidation
│   ├── model.py            # Random Forest (100 trees, depth 10), 5-fold CV
│   ├── explainability.py   # SHAP Global/Local interpretability
│   ├── detection.py        # Scapy-based 15-feature extraction & sniffer
│   └── utils.py            # Utility functions
├── data/                   # Dataset storage (ignored by git)
├── models/                 # Saved .pkl models and scalers
├── docs/                   # Documentation and architecture diagrams
├── main.py                 # Main entry point (train/explain/detect)
├── requirements.txt        # Pinned dependencies
└── LICENSE                 # Project license
```

---

## 🛠️ Installation & Setup

### 1. Prerequisites
- Python 3.9+
- Npcap (for Windows Scapy support)

### 2. Clone Repository
```bash
git clone https://github.com/ZayedOfficial/XAI-Powered-Network-Intrusion-Detection-SHAP.git
cd XAI-Powered-Network-Intrusion-Detection-SHAP
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 💻 Usage

### Training the Model
Run the full pipeline (preprocessing + training) on CICIDS-2017:
```bash
python main.py --mode train --data_dir path/to/cicids_csvs --sample 0.1
```

### SHAP Explainability
Generate SHAP summary and dependence plots:
```bash
python main.py --mode explain --model_path models/rf_model.pkl
```

### Real-Time Detection
Start the live packet sniffer (requires admin/root privileges):
```bash
python main.py --mode detect --model_path models/rf_model.pkl
```

---

## 📊 Performance Benchmarks

XAI-IDS is benchmarked on the CICIDS-2017 dataset (2.66M flows), providing the following verified performance metrics:

| Metric | Value (Mean ± Std) |
|--------|-------|
| **Accuracy** | 0.9988 ± 0.0002 |
| **Precision** | 0.9946 ± 0.0003 |
| **Recall** | 0.9946 ± 0.0003 |
| **F1-Score** | 0.9946 ± 0.0003 |
| **MCC** | 0.9940 ± 0.0004 |
| **AUC-ROC** | 0.9900 ± 0.0005 |
| **BACC** | 0.9970 ± 0.0002 |

### Confusion Matrix
| Class | BENIGN | Bot | BruteForce | Dos/Ddos | Infiltration | PortScan |
|-------|--------|-----|------------|----------|--------------|----------|
| **BENIGN** | 627,237 | 0 | 87 | 2,246 | 0 | 165 |
| **Bot** | 394 | 50 | 0 | 0 | 0 | 0 |
| **Brute Force** | 87 | 0 | 2,699 | 0 | 0 | 0 |
| **Dos/Ddos** | 1,718 | 0 | 0 | 94,363 | 0 | 0 |
| **PortScan** | 165 | 0 | 0 | 0 | 0 | 27,088 |

Detailed architecture and results can be found in [docs/architecture.md](docs/architecture.md).


## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
