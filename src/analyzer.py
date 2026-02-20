import numpy as np
from scipy.signal import find_peaks
from scipy.integrate import trapezoid
import pandas as pd

class HPLCAnalyzer:
    def __init__(self, df):
        self.df = df
        self.peaks = None
        self.peak_info = []

    def detect_peaks(self, height=10, distance=50):
        """Detects peaks in the intensity signal."""
        x = self.df['intensity'].values
        peaks, properties = find_peaks(x, height=height, distance=distance)
        self.peaks = peaks
        return peaks, properties

    def calculate_peak_areas(self):
        """Calculates area under each detected peak using trapezoidal rule."""
        if self.peaks is None:
            return []

        self.peak_info = []
        intensity = self.df['intensity'].values
        time = self.df['time'].values

        for peak_idx in self.peaks:
            # Find peak boundaries (simple threshold-based or local minima)
            # For simplicity, let's take a window around the peak
            start = max(0, peak_idx - 25)
            end = min(len(intensity) - 1, peak_idx + 25)
            
            # Refine boundaries: find where signal returns near baseline
            # This is a simplified approach
            
            peak_time = time[peak_idx]
            peak_height = intensity[peak_idx]
            
            # Integral (Area)
            area = trapezoid(intensity[start:end], time[start:end])
            
            self.peak_info.append({
                "peak_index": peak_idx,
                "retention_time": peak_time,
                "height": peak_height,
                "area": area
            })
        
        return self.peak_info

    def get_summary_table(self):
        if not self.peak_info:
            return pd.DataFrame()
        
        df_peaks = pd.DataFrame(self.peak_info)
        total_area = df_peaks['area'].sum()
        df_peaks['area_percent'] = (df_peaks['area'] / total_area) * 100
        return df_peaks

if __name__ == "__main__":
    import pandas as pd
    # Test
    t = np.linspace(0, 10, 1000)
    y = 100 * np.exp(-(t-5)**2 / 0.1) + 20 # Peak at 5
    df = pd.DataFrame({'time': t, 'intensity': y})
    analyzer = HPLCAnalyzer(df)
    analyzer.detect_peaks(height=50)
    info = analyzer.calculate_peak_areas()
    print(pd.DataFrame(info))
