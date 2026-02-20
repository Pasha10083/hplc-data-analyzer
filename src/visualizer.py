import matplotlib.pyplot as plt
import os

class HPLCVisualizer:
    def __init__(self, df):
        self.df = df

    def plot_chromatogram(self, peaks=None, title="HPLC Chromatogram", save_path=None):
        plt.figure(figsize=(12, 6))
        plt.plot(self.df['time'], self.df['intensity'], label='Signal', color='blue', linewidth=1.5)
        
        if peaks is not None:
            plt.plot(self.df['time'].iloc[peaks], self.df['intensity'].iloc[peaks], 
                     "x", label='Detected Peaks', color='red', markersize=10)
            
            # Annotate peaks
            for p in peaks:
                plt.annotate(f"{self.df['time'].iloc[p]:.2f}", 
                             (self.df['time'].iloc[p], self.df['intensity'].iloc[p]),
                             textcoords="offset points", xytext=(0,10), ha='center')

        plt.xlabel("Retention Time (min)")
        plt.ylabel("Intensity (mAU)")
        plt.title(title)
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.legend()
        
        if save_path:
            os.makedirs(os.path.dirname(save_path), exist_ok=True)
            plt.savefig(save_path)
            print(f"Plot saved to {save_path}")
        else:
            plt.show()
        plt.close()

if __name__ == "__main__":
    import pandas as pd
    import numpy as np
    t = np.linspace(0, 10, 1000)
    y = 100 * np.exp(-(t-5)**2 / 0.1)
    df = pd.DataFrame({'time': t, 'intensity': y})
    viz = HPLCVisualizer(df)
    viz.plot_chromatogram(peaks=[500], title="Test Plot", save_path="data/test_plot.png")
