# HPLC Data Cleaner & Analyzer

A Python-based tool for chromatography data processing, designed for life sciences and lab automation.

## Features
- **CSV Ingestion**: Easily load raw experimental data.
- **Noise Reduction**: Advanced smoothing using Savitzky-Golay filters.
- **Baseline Correction**: Automated drift removal for accurate integration.
- **Peak Analysis**: Auto-detect peaks and calculate area-under-the-curve (AUC).
- **Visualization**: Generate annotated chromatograms.

## Getting Started

### Prerequisites
- Python 3.12+
- Dependencies: `pandas`, `numpy`, `scipy`, `matplotlib`

### Installation
```bash
pip install -r requirements.txt
```

### Usage
1. **Generate Mock Data** (Optional):
   ```bash
   python scripts/generate_mock_data.py
   ```
2. **Run Pipeline**:
   ```bash
   python main.py
   ```

### Project Structure
- `src/`: Core processing modules.
- `scripts/`: Utility scripts.
- `data/`: Input data and generated reports.
- `main.py`: Main entry point.
