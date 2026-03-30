import torch
import torch.nn as nn

class DQMAutoencoder(nn.Module):
    def __init__(self):
        super(DQMAutoencoder, self).__init__()
        self.encoder = nn.Sequential(nn.Linear(2, 4), nn.ReLU(), nn.Linear(4, 2))
        self.decoder = nn.Sequential(nn.Linear(2, 4), nn.ReLU(), nn.Linear(4, 2))
    def forward(self, x):
        return self.decoder(self.encoder(x))

print("Anomaly Detector Architecture defined.")
