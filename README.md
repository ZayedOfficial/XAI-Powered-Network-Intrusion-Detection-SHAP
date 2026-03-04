# XAI-IDS: Explainable AI-Powered Network Intrusion Detection

[![Python 3.9](https://img.shields.io/badge/Python-3.9-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Conference](https://img.shields.io/badge/ICCCNT-2025-orange.svg)](https://icccnt.com/)
[![Accuracy](https://img.shields.io/badge/Accuracy-99.88%25-green.svg)](#performance-results)

Official implementation of the research paper:  
**"Intrusion Detection Revolution Unveiled: Random Forest Mastery on CICIDS-2017 with SHAP Insights and Real-Time Vigilance"**  
*Presented at the 16th ICCCNT 2025, IIT Indore.*

**Authors:** [Zayed Ur Rehman](mailto:zayed.22mis7073@vitapstudent.ac.in), D Santhadevi  
**Institution:** VIT-AP University, Andhra Pradesh, India

---

## 📖 Abstract
With the increasing frequency of cyberattacks, building a reliable and adaptable Intrusion Detection System (IDS) is a top priority. This study develops an IDS using the Random Forest algorithm on the CICIDS-2017 dataset. We employ rigorous data preprocessing, including IQR outlier removal and MinMaxScaler normalization. To enhance transparency, we apply SHAP (SHapley Additive exPlanations) for model interpretability and integrate Scapy for real-time packet capture and detection.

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
└── CITATION.cff            # Paper citation metadata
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

## 📊 Results Summary (Paper Metrics)

The following metrics were achieved on the full CICIDS-2017 dataset (2.66M flows) as reported in the 16th ICCCNT 2025 paper:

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

---

## 📜 Citation
If you use this work in your research, please cite:
```bibtex
@inproceedings{rehman2025intrusion,
  title={Intrusion Detection Revolution Unveiled: Random Forest Mastery on CICIDS-2017 with SHAP Insights and Real-Time Vigilance},
  author={Ur Rehman, Zayed and Santhadevi, D},
  booktitle={2025 16th International Conference on Computing Communication and Networking Technologies (ICCCNT)},
  year={2025},
  organization={IEEE}
}
```

---

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
