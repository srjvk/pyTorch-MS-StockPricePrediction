import numpy as np
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt

import torch
import torch.nn as nn
import torch.optim as optim

from sklearn.preprocessing import StandardScaler
from sklearn.metrics import root_mean_squared_error

# Set device
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Using device: {device}")

# Download stock data
ticker = 'MS'
print(f"Downloading {ticker} stock data...")
df = yf.download(ticker, '2020-01-01')

# Scale the data
scaler = StandardScaler()
df_scaled = df[['Close']].copy()
df_scaled['Close'] = scaler.fit_transform(df[['Close']])

# Create sequences
seq_length = 30
data = []

for i in range(len(df_scaled) - seq_length):
    data.append(df_scaled['Close'].iloc[i:i+seq_length].values)

data = np.array(data)
print(f"Data shape: {data.shape}")

# Split data
train_size = int(0.8 * len(data))

X_train = data[:train_size, :-1]
y_train = data[:train_size, -1]
X_test = data[train_size:, :-1]
y_test = data[train_size:, -1]

# Convert to tensors
X_train = torch.from_numpy(X_train).float().unsqueeze(-1).to(device)
y_train = torch.from_numpy(y_train).float().unsqueeze(-1).to(device)
X_test = torch.from_numpy(X_test).float().unsqueeze(-1).to(device)

print(f"X_train shape: {X_train.shape}")
print(f"y_train shape: {y_train.shape}")

# Define LSTM Model
class PredictionModel(nn.Module):
    def __init__(self, input_dim, hidden_dim, num_layers, output_dim):
        super(PredictionModel, self).__init__()
        
        self.num_layers = num_layers
        self.hidden_dim = hidden_dim
        
        self.lstm = nn.LSTM(input_dim, hidden_dim, num_layers, batch_first=True)
        self.fc = nn.Linear(hidden_dim, output_dim)
    
    def forward(self, x):
        h0 = torch.zeros(self.num_layers, x.size(0), self.hidden_dim, device=device)
        c0 = torch.zeros(self.num_layers, x.size(0), self.hidden_dim, device=device)
        
        out, (hn, cn) = self.lstm(x, (h0.detach(), c0.detach()))
        out = self.fc(out[:, -1, :])
        
        return out

# Initialize model
model = PredictionModel(input_dim=1, hidden_dim=32, num_layers=2, output_dim=1).to(device)

# Loss and optimizer
criterion = nn.MSELoss()
optimizer = optim.Adam(model.parameters(), lr=0.01)

# Training
print("\nTraining model...")
num_epochs = 200

for epoch in range(num_epochs):
    model.train()
    y_train_pred = model(X_train)
    loss = criterion(y_train_pred, y_train)
    
    if epoch % 25 == 0:
        print(f"Epoch {epoch}, Loss: {loss.item():.6f}")
    
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

print("Training complete!")

# Evaluation
model.eval()

with torch.no_grad():
    y_train_pred = model(X_train)
    y_test_pred = model(X_test)

# Convert to numpy
y_train_pred = y_train_pred.detach().cpu().numpy()
y_test_pred = y_test_pred.detach().cpu().numpy()
y_train_np = y_train.detach().cpu().numpy()

# Inverse transform to get actual prices
y_train_pred = scaler.inverse_transform(y_train_pred)
y_test_pred = scaler.inverse_transform(y_test_pred)
y_train_np = scaler.inverse_transform(y_train_np)
y_test_actual = scaler.inverse_transform(y_test.reshape(-1, 1))

# Calculate RMSE
train_rmse = root_mean_squared_error(y_train_np.flatten(), y_train_pred.flatten())
test_rmse = root_mean_squared_error(y_test_actual.flatten(), y_test_pred.flatten())

print(f"\nTrain RMSE: ${train_rmse:.2f}")
print(f"Test RMSE: ${test_rmse:.2f}")

# Plotting
fig = plt.figure(figsize=(12, 10))
gs = fig.add_gridspec(4, 1)

# Top panel - Price prediction
ax1 = fig.add_subplot(gs[:3, 0])
ax1.plot(df.iloc[-len(y_test_actual):].index, y_test_actual.flatten(), 
         color='blue', label='Actual Price', linewidth=2)
ax1.plot(df.iloc[-len(y_test_pred):].index, y_test_pred.flatten(), 
         color='green', label='Predicted Price', linewidth=2, alpha=0.7)
ax1.legend(loc='best', fontsize=12)
ax1.set_title(f"{ticker} Stock Price Prediction - Test Set", fontsize=14, fontweight='bold')
ax1.set_xlabel('Date', fontsize=12)
ax1.set_ylabel('Price ($)', fontsize=12)
ax1.grid(True, alpha=0.3)

# Bottom panel - Prediction error
ax2 = fig.add_subplot(gs[3, 0])
ax2.axhline(test_rmse, color='blue', linestyle='--', 
            label=f'RMSE: ${test_rmse:.2f}', linewidth=2)
ax2.plot(df.iloc[-len(y_test_actual):].index, 
         abs(y_test_actual.flatten() - y_test_pred.flatten()), 
         'r', label='Absolute Error', linewidth=1.5, alpha=0.7)
ax2.legend(loc='best', fontsize=10)
ax2.set_title('Prediction Error', fontsize=12, fontweight='bold')
ax2.set_xlabel('Date', fontsize=12)
ax2.set_ylabel('Error ($)', fontsize=12)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(f'{ticker}_prediction.png', dpi=300, bbox_inches='tight')
print(f"\nPlot saved as '{ticker}_prediction.png'")
plt.show()

print("\nScript completed successfully!")