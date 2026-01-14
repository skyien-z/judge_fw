import csv
from pathlib import Path
from typing import List
from .base import DatasetLoader, DataItem, DatasetInfo

class CSVDatasetLoader(DatasetLoader):
    """Loads data from CSV files."""
    
    def __init__(self, file_path: str, input_column: str = "input", id_column: str = "id"):
        self.file_path = Path(file_path)
        self.input_column = input_column
        self.id_column = id_column
    
    def load_items(self) -> List[DataItem]:
        """Load items from CSV file."""
        items = []
        
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                for i, row in enumerate(reader):
                    try:
                        items.append(DataItem(
                            input_text=str(row.get(self.input_column, "")),
                            item_id=str(row.get(self.id_column, f"item_{i}")),
                            metadata={"source_file": str(self.file_path), "row": i}
                        ))
                    except Exception as e:
                        print(f"Error processing row {i}: {e}")
                        continue
                        
        except Exception as e:
            print(f"Error loading CSV file {self.file_path}: {e}")
        
        return items
    
    def get_dataset_info(self) -> DatasetInfo:
        """Get dataset metadata."""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                total_items = sum(1 for _ in reader)
            
            return DatasetInfo(
                name=f"CSV_{self.file_path.stem}",
                total_items=total_items,
                source_type="csv",
                description=f"CSV data from {self.file_path}"
            )
        except Exception:
            return DatasetInfo(
                name=f"CSV_{self.file_path.stem}",
                total_items=0,
                source_type="csv",
                description=f"CSV data from {self.file_path} (error reading)"
            )
    
    def validate_dataset(self) -> bool:
        """Validate that CSV file exists and has required columns."""
        if not self.file_path.exists():
            print(f"Error: CSV file {self.file_path} does not exist")
            return False
        
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                columns = reader.fieldnames
                
                if self.input_column not in columns:
                    print(f"Error: Required column '{self.input_column}' not found in CSV")
                    return False
                
                return True
        except Exception as e:
            print(f"Error: CSV file {self.file_path} is not valid: {e}")
            return False