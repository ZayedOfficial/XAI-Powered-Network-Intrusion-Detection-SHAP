import pandas as pd
import numpy as np
import os
from sklearn.preprocessing import MinMaxScaler

class DatasetPreprocessor:
    """
    Implements preprocessing as per the 16th ICCCNT 2025 paper:
    - Infinite value removal (Flow Bytes/s)
    - IQR Outlier elimination
    - MinMaxScaler normalization
    - Label consolidation (DoS/DDoS)
    """
    
    def __init__(self, selected_features=None):
        if selected_features is None:
            # The 15 features identified in the research paper
            self.selected_features = [
                ' Flow Duration', ' Destination Port', ' Total Fwd Packets', 
                ' Total Backward Packets', 'Flow Bytes/s', ' Flow Packets/s', 
                ' Fwd Packet Length Mean', ' Bwd Packet Length Mean', 
                ' Flow IAT Mean', 'Fwd IAT Total', 'Bwd IAT Total', 
                ' Packet Length Mean', ' Packet Length Std', 
                ' SYN Flag Count', ' ACK Flag Count'
            ]
        else:
            self.selected_features = selected_features
            
        self.scaler = MinMaxScaler()
        
    def clean_infinites(self, df):
        """Replaces infinite values with NaN and then 0."""
        df = df.replace([np.inf, -np.inf], np.nan)
        df = df.fillna(0)
        return df

    def remove_iqr_outliers(self, df, columns):
        """
        Removes outliers using the IQR method: 
        x < Q1 - 1.5*IQR or x > Q3 + 1.5*IQR
        """
        for col in columns:
            if col == ' Label' or df[col].dtype == object:
                continue
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            df = df[(df[col] >= lower_bound) & (df[col] <= upper_bound)]
        return df

    def consolidate_labels(self, df):
        """Groups DoS/DDoS variants into a single category as per paper."""
        label_map = {
            'DoS Hulk': 'Dos/Ddos',
            'DoS GoldenEye': 'Dos/Ddos',
            'DoS slowloris': 'Dos/Ddos',
            'DoS Slowhttptest': 'Dos/Ddos',
            'DDoS': 'Dos/Ddos',
            'Heartbleed': 'Dos/Ddos'
        }
        df[' Label'] = df[' Label'].replace(label_map)
        return df

    def preprocess_pipeline(self, file_paths, sample_frac=None):
        """Complete pipeline from raw CSVs to cleaned dataframe."""
        frames = []
        full_cols = self.selected_features + [' Label']
        
        for path in file_paths:
            if not os.path.exists(path):
                print(f" File not found: {path}")
                continue
            
            print(f"Reading {os.path.basename(path)}...")
            # Using cp1252 encoding for common Windows-saved CICIDS CSVs
            df_chunk = pd.read_csv(path, usecols=full_cols, encoding='cp1252')
            
            if sample_frac:
                df_chunk = df_chunk.sample(frac=sample_frac, random_state=42)
                
            frames.append(df_chunk)
            
        df = pd.concat(frames, ignore_index=True)
        
        print(f"Data cleaning (Infinites & NaNs)...")
        df = self.clean_infinites(df)
        
        print(f"Label consolidation...")
        df = self.consolidate_labels(df)
        
        print(f"IQR Outlier removal (current rows: {len(df):,})...")
        # Note: Removing outliers can be aggressive, paper removed ~5% (140k/2.8M)
        df = self.remove_iqr_outliers(df, self.selected_features)
        print(f" Post-IQR rows: {len(df):,}")
        
        # Split features and labels
        y = df.pop(' Label')
        X = df
        
        print(f"Normalizing features with MinMaxScaler...")
        X_scaled = pd.DataFrame(self.scaler.fit_transform(X), columns=X.columns)
        
        return X_scaled, y

if __name__ == "__main__":
    # Example standalone usage
    BASE_DIR = r"C:\Users\zayed\Downloads\XAI IDS\XAI_NIDS\legacy_ogarreche\CICIDS-2017\cicids_db"
    files = [os.path.join(BASE_DIR, f) for f in os.listdir(BASE_DIR) if f.endswith('.csv')]
    
    preprocessor = DatasetPreprocessor()
    X, y = preprocessor.preprocess_pipeline(files, sample_frac=0.01) # 1% sample for testing
    
    print("\n Preprocessing Test Complete")
    print(f"X shape: {X.shape}")
    print(f"Labels: {y.unique()}")
