import pandas as pd
import numpy as np
import time
import joblib
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_validate
from sklearn.metrics import recall_score, precision_score, accuracy_score, f1_score, matthews_corrcoef, roc_auc_score, balanced_accuracy_score

class RandomForestManager:
    """
    Manages Random Forest model training and evaluation as per paper:
    - 100 decision trees, max depth 10
    - 70/30 train-test split
    - 5-fold cross-validation
    - Performance metrics: Acc, Precision, Recall, F1, MCC, AUC-ROC, BACC
    """
    
    def __init__(self, n_estimators=100, max_depth=10, random_state=42):
        self.model = RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth,
            bootstrap=True,
            n_jobs=-1,
            random_state=random_state
        )
        self.metrics = {}
        
    def train_and_evaluate(self, X, y):
        """Train model with 70/30 split and evaluate on test set."""
        print(f"Splitting dataset into 70% train and 30% test...")
        # Factorize labels for compatibility
        y_encoded, self.labels = pd.factorize(y)
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y_encoded, test_size=0.30, random_state=42, stratify=y_encoded
        )
        
        print(f"Training Random Forest (100 trees, depth 10)...")
        start = time.time()
        self.model.fit(X_train, y_train)
        train_time = time.time() - start
        print(f" Training complete in {train_time:.2f} seconds.")
        
        print(f"Evaluating on test set...")
        preds = self.model.predict(X_test)
        probs = self.model.predict_proba(X_test)
        
        # Calculate evaluation metrics
        self.metrics = {
            'accuracy': accuracy_score(y_test, preds),
            'precision': precision_score(y_test, preds, average='macro', zero_division=0),
            'recall': recall_score(y_test, preds, average='macro', zero_division=0),
            'f1_score': f1_score(y_test, preds, average='macro', zero_division=0),
            'mcc': matthews_corrcoef(y_test, preds),
            'bacc': balanced_accuracy_score(y_test, preds)
        }
        
        # AUC-ROC calculation for multi-class
        try:
            if len(self.labels) > 2:
                self.metrics['auc_roc'] = roc_auc_score(y_test, probs, multi_class='ovr', average='macro')
            else:
                self.metrics['auc_roc'] = roc_auc_score(y_test, probs[:, 1])
        except Exception as e:
            print(f" AUC-ROC calculation failed: {e}")
            self.metrics['auc_roc'] = 0.0
            
        return self.metrics

    def cross_validate_model(self, X, y, cv=5):
        """Perform 5-fold cross-validation as per paper."""
        print(f" Performing {cv}-fold cross-validation...")
        y_encoded, _ = pd.factorize(y)
        
        scoring = ['accuracy', 'precision_macro', 'recall_macro', 'f1_macro']
        cv_results = cross_validate(self.model, X, y_encoded, cv=cv, scoring=scoring)
        
        avg_results = {
            'accuracy': (cv_results['test_accuracy'].mean(), cv_results['test_accuracy'].std()),
            'precision': (cv_results['test_precision_macro'].mean(), cv_results['test_precision_macro'].std()),
            'recall': (cv_results['test_recall_macro'].mean(), cv_results['test_recall_macro'].std()),
            'f1_score': (cv_results['test_f1_macro'].mean(), cv_results['test_f1_macro'].std())
        }
        
        return avg_results

    def save_model(self, model_path, scaler=None):
        """Saves both the model and optional scaler for future use."""
        os.makedirs(os.path.dirname(model_path), exist_ok=True)
        joblib.dump(self.model, model_path)
        if scaler:
            joblib.dump(scaler, model_path.replace('.pkl', '_scaler.pkl'))
        print(f"Model artifact saved to: {model_path}")

if __name__ == "__main__":
    print(" XAI-IDS Model Training Module Loaded")
