import torch
import torch.nn as nn
import torch.nn.functional as F


class SimpleGenerator(nn.Module):
    """U-Net style – good for 256×256 floor plans"""
    def __init__(self, in_channels=1, out_channels=1):
        super().__init__()
        def down(c_in, c_out): return nn.Sequential(
            nn.Conv2d(c_in, c_out, 4, 2, 1, bias=False),
            nn.BatchNorm2d(c_out),
            nn.LeakyReLU(0.2, inplace=True)
        )
        def up(c_in, c_out): return nn.Sequential(
            nn.ConvTranspose2d(c_in, c_out, 4, 2, 1, bias=False),
            nn.BatchNorm2d(c_out),
            nn.ReLU(inplace=True)
        )

        self.enc1 = down(in_channels, 64)
        self.enc2 = down(64, 128)
        self.enc3 = down(128, 256)
        self.enc4 = down(256, 512)

        self.bottleneck = nn.Sequential(
            nn.Conv2d(512, 512, 4, 2, 1, bias=False),
            nn.ReLU(inplace=True)
        )

        self.dec4 = up(512, 256)
        self.dec3 = up(512, 128)
        self.dec2 = up(256, 64)
        self.dec1 = nn.ConvTranspose2d(128, out_channels, 4, 2, 1)

    def forward(self, x):
        e1 = self.enc1(x)
        e2 = self.enc2(e1)
        e3 = self.enc3(e2)
        e4 = self.enc4(e3)
        b  = self.bottleneck(e4)

        d4 = self.dec4(b)
        d4 = torch.cat([d4, e4], dim=1)
        d3 = self.dec3(d4)
        d3 = torch.cat([d3, e3], dim=1)
        d2 = self.dec2(d3)
        d2 = torch.cat([d2, e2], dim=1)
        out = torch.sigmoid(self.dec1(d2))
        return out
