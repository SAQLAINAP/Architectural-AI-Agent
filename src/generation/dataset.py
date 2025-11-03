import torch
from torch.utils.data import Dataset
from pathlib import Path
import cv2
import numpy as np


class FloorPlanDataset(Dataset):
    """Loads 256×256 grayscale PNGs from data/processed/*"""
    def __init__(self, root: str = "data/processed"):
        self.paths = list(Path(root).rglob("*.png"))
        print(f"[Dataset] Found {len(self.paths)} images")

    def __len__(self):
        return len(self.paths)

    def __getitem__(self, idx):
        img = cv2.imread(str(self.paths[idx]), cv2.IMREAD_GRAYSCALE)
        img = img.astype(np.float32) / 255.0          # 0-1
        return torch.from_numpy(img).unsqueeze(0)    # (1,256,256)
