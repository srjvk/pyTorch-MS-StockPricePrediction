# Stock Price Predictor

A machine learning project for predicting stock prices using LSTM (Long Short-Term Memory) neural networks.

## 📋 Overview

This project implements a deep learning model to predict stock prices using historical data. The model uses PyTorch to build an LSTM neural network that learns patterns from past stock prices to make future predictions.

## 🚀 Features

- **LSTM-based Stock Price Prediction**: Uses Long Short-Term Memory networks to capture temporal patterns in stock data
- **Data Preprocessing**: Includes data scaling and sequence preparation
- **Model Training**: Complete training pipeline with loss tracking
- **Evaluation Metrics**: RMSE (Root Mean Squared Error) for model evaluation
- **Interactive Notebooks**: Jupyter notebooks for easy experimentation

## 📁 Files

- `Main.ipynb` - Main notebook with complete LSTM implementation and training pipeline
- `Stock_Price_Predictor.ipynb` - Alternative predictor notebook
- `stock_price_predictor.py` - Python script version of the predictor

## 🛠️ Requirements

```bash
pip install torch numpy pandas yfinance matplotlib scikit-learn jupyter
```

### Key Dependencies
- `torch` - Deep learning framework
- `numpy` - Numerical computations
- `pandas` - Data manipulation
- `yfinance` - Stock data download
- `scikit-learn` - Data preprocessing and metrics
- `matplotlib` - Visualization

## 📊 Usage

### Running the Jupyter Notebook

1. Start Jupyter Notebook:
   ```bash
   jupyter notebook
   ```

2. Open `Main.ipynb`

3. Run all cells: `Kernel → Restart & Run All`

### Running the Python Script

```bash
python stock_price_predictor.py
```

## 🎯 Model Architecture

- **Input**: Sequences of 30 historical stock prices
- **LSTM Layers**: 2 layers with 32 hidden units
- **Output**: Single value prediction for next stock price
- **Loss Function**: Mean Squared Error (MSE)
- **Optimizer**: Adam with learning rate 0.01

## 📈 Results

The model is trained on 80% of the data and evaluated on the remaining 20%. Training includes:
- 200 epochs
- Loss tracking every 25 epochs
- RMSE calculation for train and test sets

## 🔧 Recent Fixes

- ✅ Completed LSTM forward method implementation
- ✅ Fixed training loop shape compatibility issues
- ✅ Resolved 3D array ValueError in inverse_transform
- ✅ Fixed yfinance FutureWarning
- ✅ Improved error handling and shape management

## 📝 Notes

- The model uses GPU if available, otherwise falls back to CPU
- Data is automatically downloaded using yfinance
- Default ticker: MS (Morgan Stanley)
- Data range: 2020-01-01 to present

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements.

## 📄 License

This project is open source and available for educational purposes.

