import hydra
from omegaconf import DictConfig
from src.judge_runner import JudgeRunner

@hydra.main(config_path="conf", config_name="config", version_base=None)
def main(cfg: DictConfig):
    print(f"Running judge: {cfg.model.name}")
    JudgeRunner(cfg).run()

if __name__ == "__main__":
    main()
