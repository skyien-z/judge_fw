import pandas as pd
from pathlib import Path
from typing import List
from src.models import JudgeResult

class AuditLogger:
    def __init__(self, output_path="outputs/judgments.csv", format="csv"):
        self.path = Path(output_path)
        self.format = format
        self.results = []  # Store in memory for batch writing
        self.path.parent.mkdir(parents=True, exist_ok=True)
        
        # Initialize CSV file if using CSV format
        if format == "csv" and not self.path.exists():
            pd.DataFrame(columns=["file", "model", "prompt", "scores", "raw", "timestamp"]).to_csv(self.path, index=False)

    def log(self, result: JudgeResult):
        """Log a single result (stored in memory for batch writing)."""
        self.results.append({
            "file": result.file_id,
            "model": result.model_used,
            "prompt": result.prompt_name,
            "scores": result.parsed_scores,
            "raw": result.raw_response,
            "timestamp": result.timestamp
        })
    
    def finalize(self):
        """Write all results at once."""
        if not self.results:
            print("No results to write")
            return
            
        try:
            # Use existing CSV logic
            df = pd.DataFrame(self.results)
            df.to_csv(self.path, index=False)
            print(f"Results written to {self.path}")     
        except Exception as e:
            print(f"Error writing results: {e}")
            # Fallback to CSV
            try:
                df = pd.DataFrame(self.results)
                csv_path = self.path.with_suffix('.csv')
                df.to_csv(csv_path, index=False)
                print(f"Results written to {csv_path} (fallback)")
            except Exception as e2:
                print(f"Error writing CSV fallback: {e2}")
