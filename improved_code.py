import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d

# === Download S&P 500 data ===
def download_spx_data(period="300d", interval="1d"):
    """Downloads S&P 500 data from Yahoo Finance."""
    return yf.download("^GSPC", period=period, interval=interval)

# === Market psychology cycle phases ===
phases = [
    "Disbelief", "Hope", "Optimism", "Belief", "Thrill", "Euphoria",
    "Complacency", "Anxiety", "Denial", "Panic", "Capitulation",
    "Anger", "Depression", "Disbelief (again)"
]

# Improved stylized curve for the psychology cycle
def create_psychology_cycle(phases):
    """Creates a more dynamic and visually appealing psychology cycle curve."""
    x = np.linspace(0, len(phases) - 1, 500)
    # A more pronounced curve using a combination of sine waves
    y_cycle = (np.sin(x * 0.5) + np.sin(x * 0.2) * 0.5) * np.exp(-0.05 * (x - 6)**2) + 0.2 * np.cos(x)
    return x, y_cycle

# === Normalize data ===
def normalize_data(data, target_range):
    """Normalizes data to a target range."""
    norm_data = (data - data.min()) / (data.max() - data.min())
    return norm_data * (max(target_range) - min(target_range)) + min(target_range)

# === Plotting function ===
def plot_market_cycle(spx_close, x_cycle, y_cycle, phases):
    """Plots the S&P 500 data against the market psychology cycle."""
    plt.style.use("seaborn-v0_8-whitegrid")
    fig, ax = plt.subplots(figsize=(16, 8))

    # Plot psychology cycle
    ax.plot(x_cycle, y_cycle, label="Market Psychology Cycle (Stylized)", 
            color="black", linestyle="--", alpha=0.7, linewidth=2)

    # Add phase labels with improved positioning
    for i, phase in enumerate(phases):
        idx = np.abs(x_cycle - i).argmin()
        rotation = 45 if i < len(phases) / 2 else -45
        vertical_offset = 0.1 if i % 2 == 0 else 0.15
        ax.text(i, y_cycle[idx] + vertical_offset, phase, ha='center', fontsize=9, rotation=rotation, 
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray", lw=0.5, alpha=0.7))

    # Normalize and overlay SPX data
    spx_norm = normalize_data(spx_close, y_cycle)
    
    # Create an interpolation function for spx_norm over its own index range
    x_original = np.linspace(0, len(phases) - 1, len(spx_norm))
    f_spx = interp1d(x_original, spx_norm.values, kind='cubic', fill_value="extrapolate")
    
    # Interpolate spx_norm to match the length of the psychology cycle for a smoother plot
    spx_interp = f_spx(x_cycle)
    
    ax.plot(x_cycle, spx_interp, label=f"S&P 500 (last {len(spx_close)} days, normalized)", color="royalblue", linewidth=2.5)

    # Highlight today's SPX
    ax.scatter(x_cycle[-1], spx_interp[-1], 
               color="red", s=120, zorder=5, label="Today", edgecolors='black')

    # Titles & legend
    ax.set_title("S&P 500 vs. Market Psychology Cycle", fontsize=18, fontweight='bold')
    ax.set_xlabel("Time (Phases)", fontsize=12)
    ax.set_ylabel("Relative Level", fontsize=12)
    ax.legend(fontsize=10)
    ax.tick_params(axis='both', which='major', labelsize=10)
    plt.tight_layout()
    plt.savefig('market_cycle.png')

# === Main execution ===
if __name__ == "__main__":
    spx_data = download_spx_data()
    spx_close_data = spx_data["Close"]
    x_cycle_data, y_cycle_data = create_psychology_cycle(phases)
    plot_market_cycle(spx_close_data, x_cycle_data, y_cycle_data, phases)


