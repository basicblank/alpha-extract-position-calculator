import streamlit as st
import pandas as pd
from PIL import Image
import os

# Page configuration
st.set_page_config(
    page_title="Alpha Extract's Position Calculator",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for dark theme and TradingView styling
st.markdown("""
<style>
    /* Main app styling */
    .stApp {
        background-color: #0c0e13;
        color: #d1d4dc;
    }

    /* Header styling */
    .main-header {
        text-align: center;
        padding: 24px 0;
        border-bottom: 1px solid #2a2e39;
        margin-bottom: 32px;
    }

    .main-title {
        font-size: 2.25rem;
        margin-bottom: 8px;
        color: #ffffff;
        font-weight: 600;
        letter-spacing: -0.025em;
    }

    .main-subtitle {
        font-size: 1rem;
        color: #868993;
        font-weight: 400;
    }

    /* Form containers */
    .form-container {
        background: #131722;
        border: 1px solid #2a2e39;
        border-radius: 8px;
        padding: 24px;
        margin-bottom: 16px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
    }

    .form-title {
        color: #ffffff;
        margin-bottom: 20px;
        font-size: 1.125rem;
        font-weight: 600;
        border-bottom: 1px solid #2a2e39;
        padding-bottom: 12px;
    }

    /* Direction buttons */
    .direction-buttons {
        display: flex;
        gap: 8px;
        margin-bottom: 16px;
    }

    .direction-btn {
        flex: 1;
        padding: 12px 16px;
        border: 1px solid #2a2e39;
        border-radius: 6px;
        background: #1e222d;
        color: #868993;
        cursor: pointer;
        transition: all 0.2s ease;
        text-align: center;
        font-weight: 500;
    }

    .direction-btn.active-long {
        border-color: #4caf50;
        background: rgba(76, 175, 80, 0.1);
        color: #4caf50;
    }

    .direction-btn.active-short {
        border-color: #f44336;
        background: rgba(244, 67, 54, 0.1);
        color: #f44336;
    }

    /* Results styling */
    .results-container {
        background: #131722;
        border: 1px solid #2a2e39;
        border-radius: 8px;
        padding: 24px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
    }

    .result-group {
        margin-bottom: 24px;
    }

    .result-group-title {
        color: #ffffff;
        margin-bottom: 16px;
        font-size: 0.875rem;
        font-weight: 600;
        padding: 8px 12px;
        background: #1e222d;
        border-radius: 4px;
        border-left: 3px solid #2962ff;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }

    .result-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 10px 0;
        border-bottom: 1px solid #2a2e39;
    }

    .result-label {
        font-weight: 500;
        color: #868993;
        font-size: 0.875rem;
    }

    .result-value {
        font-weight: 600;
        font-size: 0.875rem;
        color: #d1d4dc;
        font-family: 'SF Mono', 'Monaco', 'Inconsolata', 'Roboto Mono', monospace;
    }

    .profit {
        color: #4caf50;
    }

    .loss {
        color: #f44336;
    }

    /* Logo section */
    .logo-section {
        background: #131722;
        border: 1px solid #2a2e39;
        border-radius: 8px;
        padding: 24px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        text-align: center;
        margin-top: 16px;
    }

    .logo-wrapper {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 16px;
        padding: 16px;
        border-radius: 8px;
        background: linear-gradient(135deg, #1e222d, #252936);
        border: 1px solid #2a2e39;
    }

    .brand-name {
        font-size: 1.125rem;
        font-weight: 600;
        color: #ffffff;
        letter-spacing: -0.025em;
    }

    .brand-tagline {
        font-size: 0.75rem;
        color: #868993;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.1em;
    }

    /* Hide streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Input styling */
    .stNumberInput > div > div > input {
        background-color: #1e222d;
        border: 1px solid #2a2e39;
        color: #d1d4dc;
    }

    .stSelectbox > div > div > select {
        background-color: #1e222d;
        border: 1px solid #2a2e39;
        color: #d1d4dc;
    }
</style>
""", unsafe_allow_html=True)

def calculate_position(account_balance, risk_percentage, direction, leverage,
                      win_probability, entry_price, stop_loss, take_profit,
                      trading_fee, slippage):
    """Calculate position size and metrics including fees and slippage"""
    try:
        # Calculate risk amount
        risk_amount = account_balance * (risk_percentage / 100)

        # Apply slippage to entry and exit prices
        slippage_decimal = slippage / 100
        trading_fee_decimal = trading_fee / 100

        if direction == "long":
            # For long: entry price higher due to slippage, exit prices affected by slippage
            effective_entry_price = entry_price * (1 + slippage_decimal)
            effective_stop_loss = stop_loss * (1 - slippage_decimal)
            effective_take_profit = take_profit * (1 - slippage_decimal)

            stop_loss_distance = effective_entry_price - effective_stop_loss
            take_profit_distance = effective_take_profit - effective_entry_price
        else:  # short
            # For short: entry price lower due to slippage, exit prices affected by slippage
            effective_entry_price = entry_price * (1 - slippage_decimal)
            effective_stop_loss = stop_loss * (1 + slippage_decimal)
            effective_take_profit = take_profit * (1 + slippage_decimal)

            stop_loss_distance = effective_stop_loss - effective_entry_price
            take_profit_distance = effective_entry_price - effective_take_profit

        # Calculate position size based on risk and effective stop loss distance
        risk_per_coin = stop_loss_distance
        position_size = risk_amount / risk_per_coin

        # Calculate position value (using original entry price for margin calculation)
        position_value = position_size * entry_price
        effective_position_value = position_size * effective_entry_price

        # Calculate margin required
        margin_required = position_value / leverage

        # Check if sufficient balance
        if margin_required > account_balance:
            return None, "Insufficient balance for this position size with selected leverage"

        # Calculate gross profit and loss (before fees)
        gross_potential_profit = position_size * take_profit_distance
        gross_potential_loss = position_size * stop_loss_distance

        # Calculate trading fees
        # Entry fee + Exit fee (on the full position value)
        entry_fee = effective_position_value * trading_fee_decimal
        exit_fee_on_profit = (position_size * effective_take_profit) * trading_fee_decimal
        exit_fee_on_loss = (position_size * effective_stop_loss) * trading_fee_decimal

        # Net profit and loss (after fees)
        net_potential_profit = gross_potential_profit - entry_fee - exit_fee_on_profit
        net_potential_loss = gross_potential_loss + entry_fee + exit_fee_on_loss

        # Calculate risk/reward ratio (after fees)
        risk_reward_ratio = net_potential_profit / net_potential_loss if net_potential_loss > 0 else 0

        # Calculate expected value (after fees)
        win_prob_decimal = win_probability / 100
        loss_prob = 1 - win_prob_decimal
        expected_value = (win_prob_decimal * net_potential_profit) - (loss_prob * net_potential_loss)

        # Calculate total fees for display
        total_fees_profit_scenario = entry_fee + exit_fee_on_profit
        total_fees_loss_scenario = entry_fee + exit_fee_on_loss

        return {
            "position_size": position_size,
            "position_value": position_value,
            "effective_position_value": effective_position_value,
            "margin_required": margin_required,
            "risk_amount": risk_amount,
            "effective_entry_price": effective_entry_price,
            "effective_stop_loss": effective_stop_loss,
            "effective_take_profit": effective_take_profit,
            "gross_potential_profit": gross_potential_profit,
            "gross_potential_loss": gross_potential_loss,
            "net_potential_profit": net_potential_profit,
            "net_potential_loss": net_potential_loss,
            "risk_reward_ratio": risk_reward_ratio,
            "expected_value": expected_value,
            "total_fees_profit": total_fees_profit_scenario,
            "total_fees_loss": total_fees_loss_scenario,
            "entry_fee": entry_fee,
            "slippage_cost": abs(effective_entry_price - entry_price) * position_size
        }, None

    except Exception as e:
        return None, str(e)

def validate_inputs(account_balance, risk_percentage, asset, direction, leverage,
                   entry_price, stop_loss, take_profit, trading_fee, slippage):
    """Validate all inputs"""
    errors = []

    if account_balance <= 0:
        errors.append("Account balance must be greater than 0")
    if risk_percentage <= 0 or risk_percentage > 100:
        errors.append("Risk percentage must be between 0 and 100")
    if not asset:
        errors.append("Please select an asset")
    if not direction:
        errors.append("Please select a direction")
    if leverage <= 0:
        errors.append("Leverage must be greater than 0")
    if entry_price <= 0:
        errors.append("Entry price must be greater than 0")
    if stop_loss <= 0:
        errors.append("Stop loss must be greater than 0")
    if take_profit <= 0:
        errors.append("Take profit must be greater than 0")
    if trading_fee < 0 or trading_fee > 5:
        errors.append("Trading fee must be between 0% and 5%")
    if slippage < 0 or slippage > 5:
        errors.append("Slippage must be between 0% and 5%")

    # Direction-specific validations
    if direction == "long":
        if stop_loss >= entry_price:
            errors.append("For long positions, stop loss must be below entry price")
        if take_profit <= entry_price:
            errors.append("For long positions, take profit must be above entry price")
    elif direction == "short":
        if stop_loss <= entry_price:
            errors.append("For short positions, stop loss must be above entry price")
        if take_profit >= entry_price:
            errors.append("For short positions, take profit must be below entry price")

    return errors

# Main app
def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1 class="main-title">Alpha Extract's Position Calculator</h1>
        <p class="main-subtitle">Calculate optimal position sizes for BTC, ETH, and SOL trading</p>
    </div>
    """, unsafe_allow_html=True)

    # Create two columns
    col1, col2 = st.columns([1, 1])

    with col1:
        # Account Settings
        st.markdown('<div class="form-container">', unsafe_allow_html=True)
        st.markdown('<h3 class="form-title">Account Settings</h3>', unsafe_allow_html=True)

        account_balance = st.number_input(
            "Account Balance ($)",
            min_value=0.0,
            step=100.0,
            format="%.2f"
        )

        risk_percentage = st.number_input(
            "Risk Percentage (%)",
            min_value=0.0,
            max_value=100.0,
            value=2.0,
            step=0.1,
            format="%.1f"
        )

        st.markdown('</div>', unsafe_allow_html=True)

        # Trading Parameters
        st.markdown('<div class="form-container">', unsafe_allow_html=True)
        st.markdown('<h3 class="form-title">Trading Parameters</h3>', unsafe_allow_html=True)

        asset = st.selectbox(
            "Asset",
            ["", "BTC", "ETH", "SOL"],
            format_func=lambda x: "Select Asset" if x == "" else f"{x} ({'Bitcoin' if x == 'BTC' else 'Ethereum' if x == 'ETH' else 'Solana' if x == 'SOL' else x})"
        )

        # Direction buttons (custom implementation)
        st.markdown("**Direction**")
        direction_col1, direction_col2 = st.columns(2)

        with direction_col1:
            long_clicked = st.button("📈 LONG", key="long_btn", use_container_width=True)
        with direction_col2:
            short_clicked = st.button("📉 SHORT", key="short_btn", use_container_width=True)

        # Store direction in session state
        if long_clicked:
            st.session_state.direction = "long"
        elif short_clicked:
            st.session_state.direction = "short"

        direction = st.session_state.get("direction", "")

        if direction:
            st.success(f"Direction: {direction.upper()}")

        leverage = st.number_input(
            "Leverage (1x - 100x)",
            min_value=1,
            max_value=100,
            step=1,
            value=10
        )

        win_probability = st.number_input(
            "Win Probability (%)",
            min_value=0.0,
            max_value=100.0,
            value=50.0,
            step=0.1,
            format="%.1f"
        )

        entry_price = st.number_input(
            "Entry Price ($)",
            min_value=0.0,
            step=0.01,
            format="%.2f"
        )

        stop_loss = st.number_input(
            "Stop Loss ($)",
            min_value=0.0,
            step=0.01,
            format="%.2f"
        )

        take_profit = st.number_input(
            "Take Profit ($)",
            min_value=0.0,
            step=0.01,
            format="%.2f"
        )

        # Trading Costs Section
        st.markdown("**Trading Costs**")

        col_fee1, col_fee2 = st.columns(2)
        with col_fee1:
            trading_fee = st.number_input(
                "Trading Fee (%)",
                min_value=0.0,
                max_value=5.0,
                value=0.1,
                step=0.01,
                format="%.3f",
                help="Total trading fees (maker + taker fees combined)"
            )

        with col_fee2:
            slippage = st.number_input(
                "Slippage (%)",
                min_value=0.0,
                max_value=5.0,
                value=0.1,
                step=0.01,
                format="%.3f",
                help="Expected price slippage on entry/exit"
            )

        calculate_btn = st.button("🔄 Calculate Position", type="primary", use_container_width=True)

        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        # Results Section
        st.markdown('<div class="results-container">', unsafe_allow_html=True)
        st.markdown('<h3 class="form-title">Calculation Results</h3>', unsafe_allow_html=True)

        # Validate inputs and calculate
        errors = validate_inputs(account_balance, risk_percentage, asset, direction,
                                leverage, entry_price, stop_loss, take_profit,
                                trading_fee, slippage)

        if not errors and (calculate_btn or all([account_balance > 0, asset, direction,
                                                leverage > 0, entry_price > 0,
                                                stop_loss > 0, take_profit > 0])):

            results, error = calculate_position(
                account_balance, risk_percentage, direction, leverage,
                win_probability, entry_price, stop_loss, take_profit,
                trading_fee, slippage
            )

            if error:
                st.error(error)
            elif results:
                # Position Details
                st.markdown('<div class="result-group">', unsafe_allow_html=True)
                st.markdown('<div class="result-group-title">Position Details</div>', unsafe_allow_html=True)

                st.markdown(f"""
                <div class="result-item">
                    <span class="result-label">Position Size:</span>
                    <span class="result-value">{results['position_size']:.6f} {asset}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Position Value:</span>
                    <span class="result-value">${results['position_value']:,.2f}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Effective Entry Price:</span>
                    <span class="result-value">${results['effective_entry_price']:,.2f}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Risk Amount:</span>
                    <span class="result-value">${results['risk_amount']:,.2f}</span>
                </div>
                """, unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

                # Trading Costs
                st.markdown('<div class="result-group">', unsafe_allow_html=True)
                st.markdown('<div class="result-group-title">Trading Costs</div>', unsafe_allow_html=True)

                st.markdown(f"""
                <div class="result-item">
                    <span class="result-label">Slippage Cost:</span>
                    <span class="result-value loss">${results['slippage_cost']:,.2f}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Entry Fee:</span>
                    <span class="result-value loss">${results['entry_fee']:,.2f}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Total Fees (Win):</span>
                    <span class="result-value loss">${results['total_fees_profit']:,.2f}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Total Fees (Loss):</span>
                    <span class="result-value loss">${results['total_fees_loss']:,.2f}</span>
                </div>
                """, unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

                # Profit & Loss (Net)
                st.markdown('<div class="result-group">', unsafe_allow_html=True)
                st.markdown('<div class="result-group-title">Net Profit & Loss</div>', unsafe_allow_html=True)

                profit_class = "profit" if results['net_potential_profit'] >= 0 else "loss"
                loss_class = "loss"
                ev_class = "profit" if results['expected_value'] >= 0 else "loss"

                st.markdown(f"""
                <div class="result-item">
                    <span class="result-label">Gross Profit (Before Fees):</span>
                    <span class="result-value">${results['gross_potential_profit']:,.2f}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Net Profit (After Fees):</span>
                    <span class="result-value {profit_class}">${results['net_potential_profit']:,.2f}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Net Loss (After Fees):</span>
                    <span class="result-value {loss_class}">${results['net_potential_loss']:,.2f}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Risk/Reward Ratio:</span>
                    <span class="result-value">1:{results['risk_reward_ratio']:.2f}</span>
                </div>
                <div class="result-item">
                    <span class="result-label">Expected Value:</span>
                    <span class="result-value {ev_class}">${results['expected_value']:,.2f}</span>
                </div>
                """, unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

        else:
            # Show placeholder results
            st.markdown('<div class="result-group">', unsafe_allow_html=True)
            st.markdown('<div class="result-group-title">Position Details</div>', unsafe_allow_html=True)
            st.markdown("""
            <div class="result-item">
                <span class="result-label">Position Size:</span>
                <span class="result-value">-</span>
            </div>
            <div class="result-item">
                <span class="result-label">Position Value:</span>
                <span class="result-value">-</span>
            </div>
            <div class="result-item">
                <span class="result-label">Risk Amount:</span>
                <span class="result-value">-</span>
            </div>
            """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

            st.markdown('<div class="result-group">', unsafe_allow_html=True)
            st.markdown('<div class="result-group-title">Profit & Loss</div>', unsafe_allow_html=True)
            st.markdown("""
            <div class="result-item">
                <span class="result-label">Potential Profit:</span>
                <span class="result-value">-</span>
            </div>
            <div class="result-item">
                <span class="result-label">Potential Loss:</span>
                <span class="result-value">-</span>
            </div>
            <div class="result-item">
                <span class="result-label">Risk/Reward Ratio:</span>
                <span class="result-value">-</span>
            </div>
            <div class="result-item">
                <span class="result-label">Expected Value:</span>
                <span class="result-value">-</span>
            </div>
            """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

        if errors and calculate_btn:
            for error in errors:
                st.error(error)

        st.markdown('</div>', unsafe_allow_html=True)

        # Logo Section
        st.markdown('<div class="logo-section">', unsafe_allow_html=True)

        # Try to load logo
        logo_path = "logo.png"
        if os.path.exists(logo_path):
            try:
                logo = Image.open(logo_path)
                col_logo1, col_logo2, col_logo3 = st.columns([1, 2, 1])
                with col_logo2:
                    st.image(logo, width=150)
                    st.markdown("""
                    <div style="text-align: center; margin-top: 8px;">
                        <div class="brand-name">Alpha Extract</div>
                        <div class="brand-tagline">Trading Intelligence</div>
                    </div>
                    """, unsafe_allow_html=True)
            except:
                st.markdown("""
                <div class="logo-wrapper">
                    <div style="text-align: center;">
                        <div class="brand-name">Alpha Extract</div>
                        <div class="brand-tagline">Trading Intelligence</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="logo-wrapper">
                <div style="text-align: center;">
                    <div class="brand-name">Alpha Extract</div>
                    <div class="brand-tagline">Trading Intelligence</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
