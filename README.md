# 🌦 Weather Data ETL Pipeline (AWS End-to-End)

## 📌 Project Overview
This project demonstrates a **production-ready ETL pipeline** for ingesting, transforming, and storing weather data using **AWS services**.  
It is designed as a **portfolio project** to showcase **data engineering skills** that UK recruiters value.  

---

## 🏗 Architecture
1. **Extract**  
   - Python script (`extract_weather.py`) fetches hourly weather data from the **Open-Meteo API**.  
   - Data stored in `data/raw/weather.json`.

2. **Transform**  
   - Python script (`transform_weather.py`) cleans and reshapes data into tabular form.  
   - Outputs `data/processed/weather.csv`.

3. **Load**  
   - Data uploaded to **AWS S3** bucket.  
   - Loaded into **Amazon Redshift** using `load_weather.sql`.

4. **Orchestration**  
   - Automated with **AWS Glue** or **AWS Lambda + CloudWatch Scheduler** for daily runs.  

---

## 🛠 Tech Stack
- **Python (Pandas, Requests)** – ETL scripting  
- **AWS S3** – Data lake (raw + processed layers)  
- **AWS Glue / Lambda** – ETL orchestration  
- **Amazon Redshift** – Data warehouse  
- **SQL** – Loading & querying data  

---

## 📂 Project Structure
