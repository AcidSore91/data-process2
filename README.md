# Open Data ETL Mini-Project

A Python-based ETL (Extract, Transform, Load) workflow that fetches stock market data, processes it, and outputs a clean CSV file for dashboard use.

## 📊 Data Source

**Yahoo Finance API via yfinance library**
- **URL**: https://github.com/ranaroussi/yfinance
- **Data**: Historical stock prices for major tech companies (AAPL, GOOGL, MSFT, AMZN, META)
- **Time Range**: Last 3 months
- **No API Key Required** ✅

## 🎯 Project Overview

This project implements a complete ETL pipeline that:
1. **Extracts** stock market data from Yahoo Finance
2. **Transforms** the data with multiple operations
3. **Loads** the processed data into a CSV file

### Transformations Applied

1. ✅ **Column Selection & Renaming**: Selected relevant columns and renamed to snake_case format
2. ✅ **Computed Columns**: Added daily_change, daily_change_pct, price_range, avg_price
3. ✅ **Filtering**: Removed rows with missing values and zero volume
4. ✅ **Sorting**: Sorted by Ticker and Date
5. ✅ **Metadata**: Added processing timestamp and day of week

## 📁 Project Structure

```
data-process2/
├── data/
│   ├── raw/                    # Raw data (gitignored)
│   └── processed/
│       └── output.csv          # Final processed data
├── src/
│   └── main.py                 # ETL script
├── .gitignore                  
├── README.md                   
└── requirements.txt            # Python dependencies
```

## 🚀 How to Run

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation & Execution

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd data-process2
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the ETL pipeline**
   ```bash
   python -m src.main
   ```

4. **Check the output**
   ```bash
   cat data/processed/output.csv
   ```

## 📈 Output Description

The `data/processed/output.csv` file contains the following columns:

| Column | Description |
|--------|-------------|
| `Date` | Trading date |
| `Ticker` | Stock symbol (AAPL, GOOGL, MSFT, AMZN, META) |
| `open_price` | Opening price |
| `high_price` | Highest price of the day |
| `low_price` | Lowest price of the day |
| `close_price` | Closing price |
| `volume` | Trading volume |
| `daily_change` | Price change (close - open) |
| `daily_change_pct` | Percentage change |
| `price_range` | Daily price range (high - low) |
| `avg_price` | Average price ((high + low) / 2) |
| `processed_date` | Timestamp when data was processed |
| `day_of_week` | Day name (Monday, Tuesday, etc.) |

### Sample Output

```csv
Date,Ticker,open_price,high_price,low_price,close_price,volume,daily_change,daily_change_pct,price_range,avg_price,processed_date,day_of_week
2024-12-10,AAPL,195.50,198.25,194.80,197.30,45000000,1.80,0.92,3.45,196.52,2024-12-11 17:30:00,Tuesday
...
```

## 🛠️ Technologies Used

- **Python 3.x**
- **pandas**: Data manipulation and analysis
- **yfinance**: Yahoo Finance API wrapper for fetching stock data

## 📝 Notes

- Raw data is saved to `data/raw/` but excluded from git (see `.gitignore`)
- The pipeline fetches the latest 3 months of stock data
- All transformations are logged to console for transparency
- Summary statistics are displayed after processing

## 👤 Author

Student Project - Open Data ETL Mini-Project

## 📄 License

This project is for educational purposes.
