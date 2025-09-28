# Alpha Extract's Position Calculator

A professional crypto position calculator built with Streamlit. Calculate optimal position sizes for BTC, ETH, and SOL trading with risk management features.

## Features

- 🌙 **Dark Theme**: TradingView-inspired professional design
- 📊 **Position Sizing**: Calculate optimal position sizes based on risk management
- 📈 **Long/Short Support**: Toggle between long and short positions
- ⚡ **Real-time Calculations**: Instant results as you input data
- 🎯 **Risk Management**: Built-in risk percentage and stop loss validation
- 📱 **Responsive**: Works on desktop, tablet, and mobile

## Quick Start

### Local Development

1. **Install Python** (3.8 or higher)
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the app**:
   ```bash
   streamlit run app.py
   ```
4. **Open your browser** to `http://localhost:8501`

### Deploy to Streamlit Cloud (Free & Easy)

1. **Create a GitHub repository**:
   - Upload all files (`app.py`, `requirements.txt`, `logo.png`)
   - Make it public

2. **Deploy to Streamlit Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Set main file path: `app.py`
   - Click "Deploy"

3. **Share the link** with your friends!

### Alternative Deployment Options

#### Heroku
- Create `Procfile`: `web: sh setup.sh && streamlit run app.py`
- Create `setup.sh` with Streamlit configuration
- Deploy via Heroku CLI or GitHub integration

#### Railway
- Connect GitHub repository
- Set build command: `pip install -r requirements.txt`
- Set start command: `streamlit run app.py --server.port $PORT`

#### Render
- Connect GitHub repository
- Set build command: `pip install -r requirements.txt`
- Set start command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`

## File Structure

```
Trading Position Calculator/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── logo.png           # Alpha Extract logo
├── README.md          # This file
├── index.html         # Original web version
├── styles.css         # Original web styles
└── script.js          # Original web JavaScript
```

## How to Use

1. **Account Settings**:
   - Enter your account balance
   - Set your risk percentage (default: 2%)

2. **Trading Parameters**:
   - Select asset (BTC, ETH, or SOL)
   - Choose direction (Long 📈 or Short 📉)
   - Set leverage (1x - 100x)
   - Enter win probability
   - Input entry price, stop loss, and take profit

3. **View Results**:
   - Position size and value
   - Risk amount
   - Potential profit/loss
   - Risk/reward ratio
   - Expected value

## Technical Details

- **Frontend**: Streamlit with custom CSS
- **Styling**: TradingView-inspired dark theme
- **Calculations**: Real-time position sizing with risk management
- **Validation**: Input validation and error handling
- **Responsive**: Mobile-friendly design

## Support

For issues or questions, contact Alpha Extract team.

---

**Alpha Extract - Trading Intelligence**