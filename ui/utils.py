import cv2
import numpy as np
from pathlib import Path
import tempfile

def save_temp_image(img_np):
    """Save numpy image → temp file → return path"""
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
    cv2.imwrite(tmp.name, (img_np * 255).astype(np.uint8))
    return tmp.name
