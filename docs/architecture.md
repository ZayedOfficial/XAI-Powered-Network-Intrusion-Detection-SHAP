# XAI-IDS Architecture

## Overview
The XAI-IDS framework follows a modular pipeline designed for high-performance network intrusion detection with explainability and real-time support.

```mermaid
graph TD
    subgraph "Data Preparation"
    A[Raw CICIDS-2017 CSVs] --> B[Preprocessing]
    B --> C[IQR Outlier removal]
    C --> D[MinMaxScaler]
    D --> E[Label Consolidation]
    end

    subgraph "Core Model"
    E --> F[Random Forest Classifier]
    F --> G[100 Trees, Depth 10]
    G --> H[5-Fold Cross-Validation]
    end

    subgraph "Explainability"
    G --> I[SHAP TreeExplainer]
    I --> J[Global Summary Plot]
    I --> K[Local Dependence Plot]
    end

    subgraph "Real-Time Detection"
    L[Network Interface] --> M[Scapy Sniffer]
    M --> N[15-Feature Extraction]
    N --> G
    G --> O[Alert & Logging]
    end
```

## Modular Components

### `preprocessing.py`
Identifies and removes 140,000 anomalous records (5% of 2.8M flows). Uses Interquartile Range (IQR) for statistical cleaning and MinMaxScaler for uniform feature scaling.

### `model.py`
Configured with 100 decision trees and a maximum depth of 10. Balanced class weights and bootstrap sampling are used to manage the imbalanced nature of network traffic data.

### `explainability.py`
Quantifies feature contributions using Shapley Additive exPlanations (SHAP). Focuses on transparency into why specific flows are flagged as malicious (e.g., 'Flow Duration' impact).

### `detection.py`
Real-time sniffer utilizing Scapy. Extracts the 15 key features (e.g., Destination Port, Flow IAT Mean) and runs inference with low latency (<35ms).

## Performance Targets (Paper Benchmarks)
- **Accuracy**: 0.9988
- **Precision/Recall**: 0.9946
- **MCC**: 0.9940
- **AUC-ROC**: 0.9900
- **Balanced Accuracy (BACC)**: 0.9970
- **Latency**: <35ms during bursts
