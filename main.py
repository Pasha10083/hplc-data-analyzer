from src.data_loader import HPLCDataLoader
from src.cleaner import HPLCCleaner
from src.analyzer import HPLCAnalyzer
from src.visualizer import HPLCVisualizer
import pandas as pd
import os

def main():
    # 1. Load Data
    loader = HPLCDataLoader("data/hplc_sample.csv")
    raw_data = loader.load_csv()

    # 2. Clean Data
    cleaner = HPLCCleaner(raw_data)
    cleaned_data = (cleaner
                    .remove_missing_values()
                    .apply_smoothing()
                    .baseline_correction()
                    .get_cleaned_data())

    # 3. Analyze Data
    analyzer = HPLCAnalyzer(cleaned_data)
    peaks, _ = analyzer.detect_peaks(height=10)
    peak_stats = analyzer.calculate_peak_areas()
    summary = analyzer.get_summary_table()

    print("\nPeak Analysis Summary:")
    print(summary)

    # 4. Export Results
    os.makedirs("data", exist_ok=True)
    summary.to_csv("data/peak_summary.csv", index=False)
    print("\nSummary exported to data/peak_summary.csv")

    # 5. Visualize
    visualizer = HPLCVisualizer(cleaned_data)
    visualizer.plot_chromatogram(peaks=peaks, 
                                 title="Cleaned HPLC Chromatogram with Peak Detection",
                                 save_path="data/final_chromatogram.png")

if __name__ == "__main__":
    main()
