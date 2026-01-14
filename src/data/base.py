from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Dict, Any, Optional

@dataclass
class DataItem:
    """Represents a single data item for evaluation."""
    input_text: str
    item_id: str
    metadata: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}

@dataclass
class DatasetInfo:
    """Metadata about a dataset."""
    name: str
    total_items: int
    source_type: str
    description: Optional[str] = None

class DatasetLoader(ABC):
    """Abstract base class for loading datasets."""
    
    @abstractmethod
    def load_items(self) -> List[DataItem]:
        """Load all data items from the dataset."""
        pass
    
    @abstractmethod
    def get_dataset_info(self) -> DatasetInfo:
        """Get metadata about the dataset."""
        pass
    
    @abstractmethod
    def validate_dataset(self) -> bool:
        """Validate that the dataset is properly formatted."""
        pass
