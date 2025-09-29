import argparse
import os
from perf_monitor import PerformanceMonitor

def main():
    parser = argparse.ArgumentParser(description="Performance Monitoring Dashboard CLI")
    parser.add_argument('--generate-data', action='store_true', help="Generate sample data")
    parser.add_argument('--train-model', action='store_true', help="Train anomaly detector")
    parser.add_argument('--detect', action='store_true', help="Detect anomalies")
    parser.add_argument('--plot', action='store_true', help="Generate plots")
    parser.add_argument('--dashboard', action='store_true', help="Export dashboard data")
    parser.add_argument('--config', default='config.json', help="Path to config file")
    
    args = parser.parse_args()
    
    try:
        monitor = PerformanceMonitor(args.config)
        
        data_path = os.path.join('data', 'performance_data.csv')
        if args.generate_data:
            data = monitor.generate_sample_data()
        elif os.path.exists(data_path):
            data = pd.read_csv(data_path)
        else:
            print("No data found. Generate data first.")
            return
        
        if args.train_model or args.detect:
            data = monitor.train_anomaly_detector(data) if args.train_model else monitor.detect_anomalies(data)
        
        if args.plot:
            monitor.plot_metrics(data)
        
        if args.dashboard:
            summary = monitor.generate_dashboard_data(data)
            monitor.export_dashboard_json(summary)
            print("Run the dashboard.html to view results.")
        
        print("Monitoring complete.")
    
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()