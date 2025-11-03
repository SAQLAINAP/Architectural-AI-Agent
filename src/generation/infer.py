import torch
from .model import SimpleGenerator
from pathlib import Path
import cv2
import numpy as np

MODEL_PATH = "src/generation/generator.pth"


def load_generator(device="cpu"):
	model = SimpleGenerator()
	try:
		model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
	except Exception:
		print("No trained model found – using random weights")
		# Keep random weights in model
	model.eval()
	return model


@torch.no_grad()
def generate_plan(seed_img_path: str = None, device="cpu"):
	"""If seed_img_path is None → random noise, else conditioned on seed."""
	gen = load_generator(device)
	if seed_img_path:
		img = cv2.imread(seed_img_path, cv2.IMREAD_GRAYSCALE)
		img = cv2.resize(img, (256, 256))
		x = torch.from_numpy(img).float().unsqueeze(0).unsqueeze(0) / 255.0
	else:
		x = torch.randn(1, 1, 256, 256)

	x = x.to(device)
	try:
		out = gen(x)
		out = (out.squeeze(0).cpu().numpy()[0] * 255).astype(np.uint8)
		return out
	except Exception as e:
		# Model runtime failed (shape mismatch or similar) — fall back to random noise
		print(f"Model execution failed ({e}) – returning random plan")
		rnd = (np.random.rand(256, 256) * 255).astype(np.uint8)
		return rnd
