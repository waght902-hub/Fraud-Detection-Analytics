# Financial Transaction Fraud Detection & Risk Analytics

An end-to-end Data Analytics project analyzing 100K+ financial transactions to detect anomalies, evaluate merchant/channel risks, and prioritize fraud investigations using **SQL, Python, Machine Learning (Isolation Forest), and Power BI**.

## Project Files
- `01_data_understanding.ipynb` – Exploratory Data Analysis (EDA)
- `02_data_preprocessing.ipynb` – Data cleaning, feature engineering, and scaling
- `03_anomaly_detection.ipynb` – Anomaly detection using Isolation Forest models
- `*.sql` – Schema design & analytical queries (daily spikes, channel/merchant risk, high-frequency accounts, investigation queue, SQL-Python validation)
- `*.pkl` – Trained ML models & scalers
- `*.csv` – Core & analytical datasets (`accounts.csv`, `account_frequency_analysis.csv`, `anomaly_detection_results.csv`, etc.)
- `app.py` – Interactive web app for fraud detection analysis
- `Fraud_Detection_Analytics.pbix` – Interactive Power BI Dashboard
- `Risk Analysis Report — Financial Transaction Anomaly Detection (5-Page).pdf` – Executive 5-page findings report

## Tools & Technologies
- **Database & Querying:** SQL (Schema design, Risk Analysis, Spike Detection)
- **Programming & Analysis:** Python (Pandas, Scikit-learn, Jupyter Notebooks)
- **Anomaly Detection:** Isolation Forest
- **Visualization & BI:** Power BI
- **App Deployment:** Python (`app.py`)

## Key Business Use Cases
- Detecting unusual daily transaction spikes and high-frequency accounts.
- Assessing risk across different payment channels and merchant categories.
- Streamlining fraud investigation workflows via prioritized investigation queues.
- Cross-validating analytical insights between SQL and Python pipelines.
