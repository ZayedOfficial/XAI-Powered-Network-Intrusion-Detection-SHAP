import shap
import matplotlib.pyplot as plt
import numpy as np
import os
import joblib

class SHAPExplainer:
    """
    Implements SHAP-based interpretability as per paper:
    - TreeExplainer for Random Forest
    - Global Summary Plot
    - Beeswarm Plot
    - Local Dependence Plot for 'Flow Duration'
    """
    
    def __init__(self, model, X_test, feature_names=None):
        self.model = model
        self.X_test = X_test
        self.feature_names = feature_names if feature_names else X_test.columns
        self.explainer = shap.TreeExplainer(model)
        self.shap_values = None
        
    def calculate_shap_values(self, num_samples=100):
        """Calculates SHAP values for a subset of the test data."""
        print(f"Calculating SHAP values for {num_samples} samples...")
        self.shap_values = self.explainer.shap_values(self.X_test.iloc[:num_samples])
        return self.shap_values

    def plot_summary(self, save_path=None):
        """Generates a global SHAP summary plot."""
        plt.figure(figsize=(10, 6))
        
        # If multi-class (list), we pass the summary of all classes
        values_to_plot = self.shap_values
        if isinstance(self.shap_values, list):
            # For summary_plot with multi-class, it can take the list directly
            # but we ensure the features match
            pass
            
        shap.summary_plot(values_to_plot, self.X_test.iloc[:len(self.shap_values[0]) if isinstance(self.shap_values, list) else len(self.shap_values)], 
                         feature_names=self.feature_names, show=False)
        if save_path:
            plt.savefig(save_path, bbox_inches='tight')
            print(f"SHAP Summary Plot saved to: {save_path}")
        plt.close()

    def plot_beeswarm(self, save_path=None):
        """Generates a beeswarm plot."""
        # Beeswarm doesn't support multi-class lists directly, so we flatten or pick one
        plt.figure(figsize=(10, 6))
        try:
            # Try to plot a single class if it's a list
            vals = self.shap_values[1] if isinstance(self.shap_values, list) else self.shap_values
            shap.summary_plot(vals, self.X_test.iloc[:len(self.shap_values[0]) if isinstance(self.shap_values, list) else len(self.shap_values)], 
                             plot_type="dot", feature_names=self.feature_names, show=False)
        except:
             print("Skipping Beeswarm due to multi-class complexity")
             
        if save_path:
            plt.savefig(save_path, bbox_inches='tight')
        plt.close()

    def plot_dependence(self, feature_name=' Flow Duration', save_path=None):
        """Generates a dependence plot for a specific feature."""
        plt.figure(figsize=(10, 6))
        # Use Class 1 (Malicious/Attack usually) for the plot in multi-class
        target_values = self.shap_values[1] if isinstance(self.shap_values, list) else self.shap_values
        
        shap.dependence_plot(feature_name, target_values, 
                            self.X_test.iloc[:len(self.shap_values[0]) if isinstance(self.shap_values, list) else len(self.shap_values)], 
                            feature_names=self.feature_names, show=False)
        if save_path:
            plt.savefig(save_path, bbox_inches='tight')
            print(f"SHAP Dependence Plot for '{feature_name}' saved to: {save_path}")
        plt.close()

if __name__ == "__main__":
    print(" SHAP Explainability Module Loaded")
