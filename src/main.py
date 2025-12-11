"""
Open Data ETL Mini-Project
Author: Student Project
Description: ETL workflow to fetch stock market data using yfinance,
            perform transformations, and save processed data
"""

import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta
import os

def extract_stock_data():
    """
    Extract: Fetch stock data from Yahoo Finance using yfinance
    """
    print("=" * 60)
    print("STEP 1: EXTRACT - Fetching stock data from Yahoo Finance")
    print("=" * 60)
    
    # Define stocks to fetch (major tech companies)
    tickers = ['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'META']
    
    # Fetch data for the last 3 months
    end_date = datetime.now()
    start_date = end_date - timedelta(days=90)
    
    print(f"Fetching data for: {', '.join(tickers)}")
    print(f"Date range: {start_date.date()} to {end_date.date()}")
    
    # Download data
    data = yf.download(tickers, start=start_date, end=end_date, group_by='ticker')
    
    # Flatten multi-level columns and reset index
    df_list = []
    for ticker in tickers:
        ticker_data = data[ticker].copy()
        ticker_data['Ticker'] = ticker
        ticker_data.reset_index(inplace=True)
        df_list.append(ticker_data)
    
    # Combine all ticker data
    df = pd.concat(df_list, ignore_index=True)
    
    print(f"\n✓ Extracted {len(df)} rows of data")
    print(f"✓ Columns: {list(df.columns)}")
    print(f"\nFirst few rows:")
    print(df.head())
    
    # Save raw data
    os.makedirs('data/raw', exist_ok=True)
    df.to_csv('data/raw/raw_stock_data.csv', index=False)
    print(f"\n✓ Raw data saved to data/raw/raw_stock_data.csv")
    
    return df

def transform_data(df):
    """
    Transform: Apply multiple transformations to the data
    """
    print("\n" + "=" * 60)
    print("STEP 2: TRANSFORM - Applying transformations")
    print("=" * 60)
    
    # Transformation 1: Select and rename columns
    print("\n1. Selecting and renaming columns...")
    df = df[['Date', 'Ticker', 'Open', 'High', 'Low', 'Close', 'Volume']]
    df = df.rename(columns={
        'Open': 'open_price',
        'High': 'high_price',
        'Low': 'low_price',
        'Close': 'close_price',
        'Volume': 'volume'
    })
    print("   ✓ Columns renamed to snake_case format")
    
    # Transformation 2: Compute new columns
    print("\n2. Computing new columns...")
    df['daily_change'] = df['close_price'] - df['open_price']
    df['daily_change_pct'] = ((df['close_price'] - df['open_price']) / df['open_price'] * 100).round(2)
    df['price_range'] = df['high_price'] - df['low_price']
    df['avg_price'] = ((df['high_price'] + df['low_price']) / 2).round(2)
    print("   ✓ Added: daily_change, daily_change_pct, price_range, avg_price")
    
    # Transformation 3: Filter rows
    print("\n3. Filtering rows...")
    initial_count = len(df)
    df = df.dropna()  # Remove any rows with missing values
    df = df[df['volume'] > 0]  # Keep only rows with actual trading volume
    print(f"   ✓ Filtered from {initial_count} to {len(df)} rows")
    
    # Transformation 4: Sort values
    print("\n4. Sorting values...")
    df = df.sort_values(by=['Ticker', 'Date'], ascending=[True, False])
    print("   ✓ Sorted by Ticker (ascending) and Date (descending)")
    
    # Transformation 5: Add metadata columns
    print("\n5. Adding metadata columns...")
    df['processed_date'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    df['day_of_week'] = pd.to_datetime(df['Date']).dt.day_name()
    print("   ✓ Added: processed_date, day_of_week")
    
    print(f"\n✓ Transformation complete!")
    print(f"✓ Final shape: {df.shape}")
    print(f"\nTransformed data preview:")
    print(df.head(10))
    
    return df

def load_data(df):
    """
    Load: Save the transformed data to CSV
    """
    print("\n" + "=" * 60)
    print("STEP 3: LOAD - Saving processed data")
    print("=" * 60)
    
    # Ensure output directory exists
    os.makedirs('data/processed', exist_ok=True)
    
    # Save processed data
    output_path = 'data/processed/output.csv'
    df.to_csv(output_path, index=False)
    
    print(f"✓ Processed data saved to {output_path}")
    print(f"✓ Total rows: {len(df)}")
    print(f"✓ Total columns: {len(df.columns)}")
    
    # Generate summary statistics
    print("\n" + "=" * 60)
    print("SUMMARY STATISTICS")
    print("=" * 60)
    
    summary = df.groupby('Ticker').agg({
        'close_price': ['mean', 'min', 'max'],
        'volume': 'sum',
        'daily_change_pct': 'mean'
    }).round(2)
    
    print(summary)
    
    return output_path

def main():
    """
    Main ETL workflow
    """
    print("\n" + "=" * 60)
    print("OPEN DATA ETL MINI-PROJECT")
    print("Stock Market Data Analysis")
    print("=" * 60)
    
    try:
        # ETL Pipeline
        raw_data = extract_stock_data()
        transformed_data = transform_data(raw_data)
        output_file = load_data(transformed_data)
        
        print("\n" + "=" * 60)
        print("✓ ETL PIPELINE COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print(f"\nOutput file: {output_file}")
        print("You can now use this data for dashboard creation or further analysis.")
        
    except Exception as e:
        print(f"\n✗ Error occurred: {str(e)}")
        raise

if __name__ == "__main__":
    main()
