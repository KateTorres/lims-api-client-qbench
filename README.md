# LIMS-API-CLIENT-QBENCH

This is a simple program that simulates QBench LIMS-> SAP ERP integration. It was written to practice REST calls and as a cheatsheet for the future projects.

Instead of using real QBench or SAP, this code uses a fake REST API called JSONPlaceholder and simulated LIMS integration with the following resources:

GET https://jsonplaceholder.typicode.com/posts/<id>
POST https://jsonplaceholder.typicode.com/comments
(This is a website designed for practicing API calls and will return gibberish sentences in pseudo languages)

### Run program

- Clone this repo
- Start virtual environment
- Install dependancies (python -m webapp.app)

- User interface opens in a browser (localhost 5000) and user enters sample ID.
- Sample ID is passed from LIMS to SAP.
- All activity is logged.

## Project structure:
```
lims-api-client-qbench/
│
├── main.py
├── requirements.txt
│
├── lims_api_client_qbench/
│ ├── init.py
│ ├── config.py
│ ├── lims_client.py
│ ├── erp_client.py
│ ├── integrator.py
│ ├── utils.py
│
└── scripts/
├── step01_smoke_test.py
├── step02_test_lims_client.py
├── step03_test_erp_client.py
```

## Install requirements:
python -m venv venv
source venv/bin/activate   (Linux/macOS)
.\venv\Scripts\Activate.ps1   (Windows PowerShell)

pip install -r requirements.txt
python main.py --sample-id 1