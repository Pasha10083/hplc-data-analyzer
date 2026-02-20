import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class HPLCDataLoader:
    def __init__(self, filepath):
        self.filepath = filepath
        self.data = None

    def load_csv(self):
        try:
            logging.info(f"Loading data from {self.filepath}")
            self.data = pd.read_csv(self.filepath)
            self._validate_data()
            return self.data
        except Exception as e:
            logging.error(f"Error loading CSV: {e}")
            raise

    def _validate_data(self):
        required_cols = ['time', 'intensity']
        for col in required_cols:
            if col not in self.data.columns:
                raise ValueError(f"Missing required column: {col}")
        
        # Check for missing values
        if self.data.isnull().values.any():
            logging.warning("Data contains missing values. Cleaning recommended.")
        
        logging.info("Data validation successful.")

if __name__ == "__main__":
    loader = HPLCDataLoader("data/hplc_sample.csv")
    data = loader.load_csv()
    print(data.head())
