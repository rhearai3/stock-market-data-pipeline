import psycopg2

DB_USER = "postgres"
DB_PASS = "Courtour32001@"
DB_HOST = "127.0.0.1"
DB_PORT = "5432"
DB_NAME = "financial_data"

conn = psycopg2.connect(user = DB_USER, password = DB_PASS, host = DB_HOST, port = DB_PORT, dbname = DB_NAME)

cursor = conn.cursor()

create_instruments = """ CREATE TABLE IF NOT EXISTS instruments(
instrument_token BIGINT PRIMARY KEY,
exchange TEXT,
tradingsymbol TEXT,
instrument_type TEXT,
underlying TEXT,
strike NUMERIC,
option_type TEXT,
expiry_date DATE,
lot_size INT,
tick_size INT,
metadata JSONB,
created_at TIMESTAMPTZ DEFAULT now()
);
"""

cursor.execute(create_instruments)
print("Instruments table created successfully!")

create_ticks = """ CREATE TABLE IF NOT EXISTS ticks(
id BIGSERIAL PRIMARY KEY,
instrument_token BIGINT NOT NULL REFERENCES instruments(instrument_token),
timestamp TIMESTAMPTZ NOT NULL,
last_price NUMERIC,
last_quantity NUMERIC,
bid_price NUMERIC,
bid_quantity BIGINT, 
ask_price NUMERIC,
ask_quantity BIGINT,
volume BIGINT,
oi BIGINT,
depth JSONB,
raw JSONB,
received_at TIMESTAMPTZ DEFAULT now()
);
"""

cursor.execute(create_ticks)
print("Ticks table created successfully!")

create_oi = """ CREATE TABLE IF NOT EXISTS oi_snapshots(
id BIGINT PRIMARY KEY,
instrument_token BIGINT NOT NULL REFERENCES instruments(instrument_token),
underlying TEXT NOT NULL,
strike TEXT NOT NULL,
option_type TEXT NOT NULL CHECK (option_type IN ('CE','PE')),
timestamp TIMESTAMPTZ NOT NULL,
oi BIGINT,
raw JSONB, 
created_at TIMESTAMPTZ DEFAULT now()
);
"""

cursor.execute(create_oi)
print("OI Snapshots created successfully!")

candle_snapshots = """CREATE TABLE IF NOT EXISTS candles (
    id BIGSERIAL PRIMARY KEY,
    instrument_token BIGINT NOT NULL REFERENCES instruments(instrument_token),
    timeframe TEXT NOT NULL, 
    bucket_start TIMESTAMPTZ NOT NULL,
    open NUMERIC,
    high NUMERIC,
    low NUMERIC,
    close NUMERIC,
    volume BIGINT DEFAULT 0,
    oi BIGINT,
    created_at TIMESTAMPTZ DEFAULT now(),
    updated_at TIMESTAMPTZ DEFAULT now(),
    UNIQUE (instrument_token, timeframe, bucket_start)
);
"""

cursor.execute(candle_snapshots)
print("Candle Snapshots created successfully!")

conn.commit()
cursor.close()
conn.close()
print("All tables created successfully!")



