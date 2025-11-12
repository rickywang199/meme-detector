import os, yaml
from typing import Optional


def __init__(self, config_path: str):
    with open(config_path,"r") as f:
        cfg = yaml.safe_load(f)
    self.mappings = cfg.get("mappings",{})
    self.display = cfg.get("display",{"overlay": False, "show_name": True, "dwell_frames": 25})

def path_for(self, gesture_name:str) -> Optional[str]:
    p = self.mappings.get(gesture_name)
    return p if p and os.path.exists(p) else None