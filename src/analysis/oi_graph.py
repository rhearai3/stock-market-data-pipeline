import psycopg2
import pandas as pd 
import matplotlib.pyplot as plt 

DB = {
    'user' : 'postgres',
    'password' : 'Courtour32001@',
    'host' : '127.0.0.1',
    'port' : 5432,
    'dbname' : 'financial_data'
}

def fetch_strike_data(underlying, strike, limit=50):
    query = """ 
    SELECT bucket_start, oi_ce, oi_pe, pcr, oi_imbalance
    FROM strike_analytics_5m
    WHERE underlying = %s and strike = %s
    ORDER BY bucket_start DESC
    LIMIT %s
    """
    conn = psycopg2.connect(**DB)
    df = pd.read_sql_query(query, conn, params = (underlying, strike, limit), parse_dates=['bucket_start'])
    conn.close()
    return df.sort_values('bucket_start')

def plot_oi_imbalance(df, underlying, strike):
    fig, ax1 = plt.subplots(figsize=(12,6))

    ax1.plot(df['bucket_start'], df['oi_ce'], label='OI CE', marker='o')
    ax1.plot(df['bucket_start'], df['oi_pe'], label='OI PE', marker='o')
    ax1.set_xlabel('Time (5-min buckets)')
    ax1.set_ylabel('Open Interest')
    ax1.legend(loc='upper left')

    ax2 = ax1.twinx()
    ax2.plot(df['bucket_start'], df['oi_imbalance'], label='OI Imbalance', color='orange', marker='x', linestyle='--')
    ax2.set_ylabel('OI Imbalance (bid/ask)')
    ax2.legend(loc='upper right')

    plt.title(f'{underlying} {strike} — 5-min OI & Imbalance')
    plt.grid(True)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    underlying = 'NIFTY'
    strike = 21000
    df = fetch_strike_data(underlying, strike, limit=50)
    plot_oi_imbalance(df, underlying, strike)

