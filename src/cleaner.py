import pandas as pd
import numpy as np
from scipy.signal import savgol_filter

class HPLCCleaner:
    def __init__(self, df):
        self.df = df.copy()

    def remove_missing_values(self):
        original_len = len(self.df)
        self.df.dropna(inplace=True)
        cleaned_len = len(self.df)
        if original_len != cleaned_len:
            print(f"Removed {original_len - cleaned_len} rows with missing values.")
        return self

    def apply_smoothing(self, window_size=11, poly_order=2):
        """Applies Savitzky-Golay filter to smooth the signal."""
        self.df['intensity'] = savgol_filter(self.df['intensity'], window_size, poly_order)
        return self

    def baseline_correction(self):
        """Simple baseline subtraction (linear drift). 
        Real HPLC often uses rolling minimum or specialized algorithms."""
        p = np.polyfit(self.df['time'], self.df['intensity'], 1)
        baseline = np.polyval(p, self.df['time'])
        # Only subtract if it improves things, or use a more robust method.
        # For now, let's just do a simple rolling minimum as a better baseline approximation.
        rolling_min = self.df['intensity'].rolling(window=100, center=True).min().ffill().bfill()
        self.df['intensity'] = self.df['intensity'] - rolling_min
        # Ensure intensity is non-negative
        self.df['intensity'] = self.df['intensity'].clip(lower=0)
        return self

    def get_cleaned_data(self):
        return self.df

if __name__ == "__main__":
    import pandas as pd
    # Test with dummy data
    data = pd.DataFrame({
        'time': np.linspace(0, 10, 100),
        'intensity': np.random.normal(5, 1, 100)
    })
    cleaner = HPLCCleaner(data)
    cleaned = cleaner.remove_missing_values().apply_smoothing(window_size=5).get_cleaned_data()
    print(cleaned.head())
