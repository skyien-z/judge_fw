from src.models.base_judge import get_model
from omegaconf import DictConfig
from src.config import load_env
from src.logger import AuditLogger
from src.prompt_loader import PromptTemplate
from src.data.loaders import CSVDatasetLoader
import pandas as pd

class JudgeRunner:
    def __init__(self, cfg: DictConfig):
        self.cfg = cfg
        self.env = load_env() 
        self.model_name = cfg["model"]["model_name"]

        # Instantiate the model class dynamically (Hydra magic)
        self.model = get_model(model_cfg=cfg["model"], env=self.env)

        # Load prompt template
        self.prompt = PromptTemplate(cfg.prompt.prompt_file)
        
        # Create dataset loader
        self.df = pd.read_csv(cfg["dataset"]["file_path"])
        

    def run(self):
        print(f"Running judge {self.model_name} with prompt {self.prompt.name}")
        for index, row in self.df.iterrows():
            generated_classification = self.model.score(row["Regulation Title"], 
                row["Text"], str(row["Authorizing Statute/Authority"]), str(row["Authorizing Statute Text"]),
                self.prompt)
            self.df.loc[index, "gpt5_baseline"] = generated_classification

        # Save back to CSV
        self.df.to_csv("data/outputs/gpt5_with_auth_shorter.csv", index=False)

            
    
