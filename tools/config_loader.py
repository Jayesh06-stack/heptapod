import yaml
import os

def load_dqm_config(config_path="deployment/configs/dqm_thresholds.yaml"):
    if not os.path.exists(config_path):
        print(f"Error: Configuration file not found at {config_path}")
        return None
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
        print("Configuration Loaded Successfully.")
        return config

if __name__ == "__main__":
    cfg = load_dqm_config()
    print(f"Station: {cfg['detector_settings']['station']}")
    print(f"PT Threshold: {cfg['thresholds']['pt_min']}")
