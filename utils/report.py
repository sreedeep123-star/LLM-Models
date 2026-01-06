import pandas as pd 
import os 
from datetime import datetime

def generate_report(prompt: str,responses: dict):
    os.makedirs("data/comparison_reports", exist_ok=True)
    rows =[]
    for model, output in responses.items():
        rows.append({
            "Prompt": prompt,
            "Model": model,
            "Response": output,
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
    df = pd.DataFrame(rows)
    report_path = "data/comparison_reports/report.csv"
    df.to_csv(report_path, index=False)
    return report_path
