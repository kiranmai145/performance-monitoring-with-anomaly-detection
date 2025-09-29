import json
import os
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from datetime import datetime
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

class PerformanceMonitor:
    def __init__(self, config_path=None):
        self.config = self.load_config(config_path)
        self.model = None
        self.products = self.config.get('products', 100)  # Simulate 100+ products

    def load_config(self, config_path):
        default_config = {
            "anomaly_threshold": -0.5,
            "products": 100,
            "metrics": ["cpu", "memory", "response_time"],
            "detection_method": "isolation_forest",
            "train_size": 1000
        }
        if config_path and os.path.exists(config_path):
            with open(config_path, 'r') as f:
                user_config = json.load(f)
            default_config.update(user_config)
        return default_config

    def generate_sample_data(self, num_samples=1000, save_to_file=True):
        """Generate simulated performance data for multiple products."""
        np.random.seed(42)
        data = []
        for _ in range(self.config['products']):
            base_cpu = np.random.uniform(10, 80)
            base_mem = np.random.uniform(20, 90)
            base_resp = np.random.uniform(50, 500)
            
            for i in range(num_samples):
                # Normal variation
                cpu = base_cpu + np.random.normal(0, 5)
                mem = base_mem + np.random.normal(0, 10)
                resp = base_resp + np.random.normal(0, 50)
                
                # Occasional anomalies
                if np.random.random() < 0.02:  # 2% anomaly rate
                    cpu += np.random.choice([-30, 40])  # Spike or drop
                    mem += np.random.choice([-20, 30])
                    resp += np.random.choice([-200, 300])
                
                data.append({
                    'timestamp': datetime.now().isoformat(),
                    'product_id': f"product_{_ + 1}",
                    'cpu_usage': max(0, min(100, cpu)),
                    'memory_usage': max(0, min(100, mem)),
                    'response_time': max(0, resp)
                })
        
        df = pd.DataFrame(data)
        if save_to_file:
            df.to_csv(os.path.join('data', 'performance_data.csv'), index=False)
            print(f"Sample data generated and saved to data/performance_data.csv")
        return df

    def train_anomaly_detector(self, data):
        """Train Isolation Forest for anomaly detection."""
        features = ['cpu_usage', 'memory_usage', 'response_time']
        X = data[features].values
        
        self.model = IsolationForest(contamination=0.02, random_state=42)
        self.model.fit(X)
        
        data['anomaly_score'] = self.model.decision_function(X)
        data['is_anomaly'] = self.model.predict(X) == -1
        
        anomalies = data[data['is_anomaly']]
        print(f"Detected {len(anomalies)} anomalies out of {len(data)} samples.")
        return data

    def detect_anomalies(self, data):
        """Detect anomalies using trained model."""
        if self.model is None:
            raise ValueError("Model not trained. Run train_anomaly_detector first.")
        
        features = ['cpu_usage', 'memory_usage', 'response_time']
        X = data[features].values
        
        data['anomaly_score'] = self.model.decision_function(X)
        data['is_anomaly'] = self.model.predict(X) == -1
        
        return data

    def generate_dashboard_data(self, data):
        """Prepare data for dashboard: summary stats and anomalies."""
        summary = {
            'total_products': self.config['products'],
            'total_samples': len(data),
            'anomaly_count': data['is_anomaly'].sum(),
            'avg_cpu': data['cpu_usage'].mean(),
            'avg_memory': data['memory_usage'].mean(),
            'avg_response': data['response_time'].mean(),
            'anomalies': data[data['is_anomaly']].to_dict('records')
        }
        return summary

    def plot_metrics(self, data, save_to_file=True):
        """Generate plots for dashboard."""
        fig, axs = plt.subplots(2, 2, figsize=(12, 10))
        
        # CPU usage
        axs[0, 0].hist(data['cpu_usage'], bins=50, alpha=0.7)
        axs[0, 0].set_title('CPU Usage Distribution')
        axs[0, 0].set_xlabel('CPU %')
        
        # Memory usage
        axs[0, 1].hist(data['memory_usage'], bins=50, alpha=0.7)
        axs[0, 1].set_title('Memory Usage Distribution')
        axs[0, 1].set_xlabel('Memory %')
        
        # Response time
        axs[1, 0].hist(data['response_time'], bins=50, alpha=0.7)
        axs[1, 0].set_title('Response Time Distribution')
        axs[1, 0].set_xlabel('ms')
        
        # Anomalies
        anomalies = data[data['is_anomaly']]
        axs[1, 1].scatter(data['cpu_usage'], data['response_time'], c=data['is_anomaly'], cmap='coolwarm', alpha=0.5)
        axs[1, 1].scatter(anomalies['cpu_usage'], anomalies['response_time'], color='red', s=50, label='Anomalies')
        axs[1, 1].set_title('CPU vs Response Time (Anomalies Highlighted)')
        axs[1, 1].legend()
        
        plt.tight_layout()
        if save_to_file:
            plt.savefig(os.path.join('output', 'performance_plots.png'))
            print("Plots saved to output/performance_plots.png")
        plt.show()
        return fig

    def export_dashboard_json(self, summary, filename='dashboard_data.json'):
        """Export data for JS dashboard."""
        with open(os.path.join('output', filename), 'w') as f:
            json.dump(summary, f, indent=2)
        print(f"Dashboard data exported to output/{filename}")

# Example usage in code
if __name__ == "__main__":
    monitor = PerformanceMonitor()
    data = monitor.generate_sample_data()
    data = monitor.train_anomaly_detector(data)
    summary = monitor.generate_dashboard_data(data)
    monitor.plot_metrics(data)
    monitor.export_dashboard_json(summary)