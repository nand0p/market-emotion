# S&P 500 vs. Market Psychology Cycle Visualization

This project provides a Python script to visualize the S&P 500 index against a stylized market psychology cycle. The script downloads historical S&P 500 data, normalizes it, and overlays it on a custom-generated market psychology curve.

## Features

- Downloads S&P 500 historical data using `yfinance`.
- Generates a stylized market psychology cycle curve.
- Normalizes S&P 500 data to fit the psychology cycle for comparative visualization.
- Plots the S&P 500 data and the psychology cycle on a single chart.
- Highlights the current position of the S&P 500 on the chart.
- Modular and easy-to-understand code structure.

## Requirements

To run this script, you need the following Python libraries:

- `yfinance`
- `numpy`
- `matplotlib`
- `scipy`
- `seaborn`

YouYou can install them using pip:

```bash
pip install yfinance numpy matplotlib scipy seaborn
```

## Usage

1. Save the provided `improved_code.py` file to your local machine.
2. Run the script from your terminal:

```bash
python improved_code.py
```

This will generate a plot titled "S&P 500 vs. Market Psychology Cycle" and save it as `market_cycle.png` in the same directory.

## Code Structure

- `download_spx_data(period="300d", interval="1d")`: Downloads S&P 500 data.
- `create_psychology_cycle(phases)`: Generates the stylized psychology curve.
- `normalize_data(data, target_range)`: Normalizes data to a specified range.
- `plot_market_cycle(spx_close, x_cycle, y_cycle, phases)`: Plots the data and handles visualization.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.


