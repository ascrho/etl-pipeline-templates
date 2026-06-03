-- Staging table for international trade data (OEC format)
CREATE TABLE IF NOT EXISTS trades (
    id                SERIAL PRIMARY KEY,
    country_id        VARCHAR(10),
    country_origin_id VARCHAR(10),
    year              INTEGER,
    commodity_id      VARCHAR(20),
    trade_usd         NUMERIC(18, 2),
    quantity          NUMERIC(18, 4),
    weight            NUMERIC(18, 4),
    flow              VARCHAR(10)     -- Import / Export
);

-- Dimension: Countries
CREATE TABLE IF NOT EXISTS dim_country (
    country_id   VARCHAR(10) PRIMARY KEY,
    country_name VARCHAR(200),
    region       VARCHAR(100),
    continent    VARCHAR(50)
);

-- Dimension: HS commodity codes
CREATE TABLE IF NOT EXISTS dim_hs_code (
    hs_code      VARCHAR(20) PRIMARY KEY,
    description  VARCHAR(500),
    section      VARCHAR(100),
    chapter      VARCHAR(100)
);

-- Dimension: Trade flow
CREATE TABLE IF NOT EXISTS dim_flow (
    flow_id   SERIAL PRIMARY KEY,
    flow_type VARCHAR(10) UNIQUE  -- Import / Export
);

-- Dimension: Year
CREATE TABLE IF NOT EXISTS dim_year (
    year_id   INTEGER PRIMARY KEY,
    decade    INTEGER,
    century   INTEGER
);

-- Fact table (star schema)
CREATE TABLE IF NOT EXISTS fact_trades (
    trade_id          SERIAL PRIMARY KEY,
    country_id        VARCHAR(10) REFERENCES dim_country(country_id),
    origin_country_id VARCHAR(10) REFERENCES dim_country(country_id),
    hs_code           VARCHAR(20) REFERENCES dim_hs_code(hs_code),
    flow_id           INTEGER     REFERENCES dim_flow(flow_id),
    year_id           INTEGER     REFERENCES dim_year(year_id),
    trade_usd         NUMERIC(18, 2),
    quantity          NUMERIC(18, 4),
    weight            NUMERIC(18, 4)
);
