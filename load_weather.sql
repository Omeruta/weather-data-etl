-- Create schema if not exists
CREATE SCHEMA IF NOT EXISTS weather;

-- Create target table
CREATE TABLE IF NOT EXISTS weather.daily_weather (
    timestamp TIMESTAMP,
    temperature FLOAT,
    humidity FLOAT,
    windspeed FLOAT
);

-- Load from S3 into Redshift (adjust bucket + IAM role ARN)
COPY weather.daily_weather
FROM 's3://weather-chiedozie-data/processed/weather.csv'
IAM_ROLE 'arn:aws:iam::YOUR_AWS_ACCOUNT:role/RedshiftCopyRole'
CSV IGNOREHEADER 1;
