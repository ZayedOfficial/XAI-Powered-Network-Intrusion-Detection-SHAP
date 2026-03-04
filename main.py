import os
import argparse

def main():
    parser = argparse.ArgumentParser(description="XAI-IDS: Explainable AI-based Intrusion Detection System")
    parser.add_argument('--mode', type=str, choices=['train', 'explain', 'detect'], default='train',
                        help='Mode of operation: train (model training), explain (SHAP analysis), detect (real-time)')
    parser.add_argument('--data_dir', type=str, default='legacy_ogarreche/CICIDS-2017/cicids_db',
                        help='Directory containing raw CSV datasets')
    parser.add_argument('--model_path', type=str, default='models/rf_model.pkl',
                        help='Path to save/load the trained model')
    parser.add_argument('--sample', type=float, default=None,
                        help='Fraction of data to sample (e.g., 0.1 for 10%)')
    
    args = parser.parse_args()

    if args.mode == 'train':
        from src.preprocessing import DatasetPreprocessor
        from src.model import RandomForestManager
        print("Starting XAI-IDS Training Pipeline...")
        
        # 1. Preprocessing
        files = [os.path.join(args.data_dir, f) for f in os.listdir(args.data_dir) if f.endswith('.csv')]
        preprocessor = DatasetPreprocessor()
        X, y = preprocessor.preprocess_pipeline(files, sample_frac=args.sample)
        
        # 2. Training
        rf_manager = RandomForestManager()
        metrics = rf_manager.train_and_evaluate(X, y)
        
        print("\n" + "="*30 + " PERFORMANCE SUMMARY " + "="*30)
        for k, v in metrics.items():
            print(f"{k.upper():<15}: {v:.4f}")
        print("="*81)
        
        # 3. Save artifacts
        rf_manager.save_model(args.model_path, scaler=preprocessor.scaler)
        
    elif args.mode == 'explain':
        from src.preprocessing import DatasetPreprocessor
        from src.explainability import SHAPExplainer
        print("Starting SHAP Explainability Analysis...")
        if not os.path.exists(args.model_path):
            print(f"Error: Model not found at {args.model_path}. Please train first.")
            return
            
        # Re-load some data for explanation
        files = [os.path.join(args.data_dir, f) for f in os.listdir(args.data_dir) if f.endswith('.csv')]
        preprocessor = DatasetPreprocessor()
        X, y = preprocessor.preprocess_pipeline(files, sample_frac=0.01) # Small sample for SHAP
        
        import joblib
        model = joblib.load(args.model_path)
        
        explainer = SHAPExplainer(model, X)
        explainer.calculate_shap_values(num_samples=100)
        
        os.makedirs('images', exist_ok=True)
        explainer.plot_summary(save_path='images/shap_summary.png')
        explainer.plot_dependence(save_path='images/shap_dependence_duration.png')
        
    elif args.mode == 'detect':
        from src.detection import RealTimeIDSHandler
        print("Starting Real-Time Intrusion Detection...")
        scaler_path = args.model_path.replace('.pkl', '_scaler.pkl')
        if not os.path.exists(args.model_path) or not os.path.exists(scaler_path):
            print("Error: Model or Scaler not found. Please train first.")
            return
            
        ids_handler = RealTimeIDSHandler(args.model_path, scaler_path)
        # Interface can be passed via user input or additional args
        ids_handler.start_sniffing()

if __name__ == "__main__":
    main()
