import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from .dataset import FloorPlanDataset
from .model import SimpleGenerator
from tqdm import tqdm
import os

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
dataset = FloorPlanDataset()
loader = DataLoader(dataset, batch_size=16, shuffle=True, num_workers=2)

gen = SimpleGenerator().to(device)
disc = nn.Sequential(  # simple PatchGAN
    nn.Conv2d(1, 64, 4, 2, 1), nn.LeakyReLU(0.2),
    nn.Conv2d(64, 128, 4, 2, 1), nn.BatchNorm2d(128), nn.LeakyReLU(0.2),
    nn.Conv2d(128, 1, 4, 1, 1)
).to(device)

opt_g = torch.optim.Adam(gen.parameters(), lr=2e-4, betas=(0.5, 0.999))
opt_d = torch.optim.Adam(disc.parameters(), lr=2e-4, betas=(0.5, 0.999))

criterion = nn.BCEWithLogitsLoss()

EPOCHS = 30
for epoch in range(1, EPOCHS+1):
    for real in tqdm(loader, desc=f"Epoch {epoch}"):
        real = real.to(device)
        # ---- Discriminator ----
        fake = gen(real.detach())
        d_real = disc(real)
        d_fake = disc(fake.detach())
        loss_d = criterion(d_real, torch.ones_like(d_real)) + \
                 criterion(d_fake, torch.zeros_like(d_fake))
        opt_d.zero_grad(); loss_d.backward(); opt_d.step()

        # ---- Generator ----
        d_fake = disc(fake)
        loss_g = criterion(d_fake, torch.ones_like(d_fake))
        opt_g.zero_grad(); loss_g.backward(); opt_g.step()

    print(f"Epoch {epoch} – D:{loss_d.item():.4f} G:{loss_g.item():.4f}")

    if epoch % 5 == 0:
        torch.save(gen.state_dict(), f"src/generation/generator_ep{epoch}.pth")
torch.save(gen.state_dict(), "src/generation/generator.pth")
print("Training finished – model saved")
