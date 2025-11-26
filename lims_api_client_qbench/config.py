"""
Central configuration file for the lims-api-client-qbench project.
"""

import os

# Fake LIMS endpoint (JSONPlaceholder)
LIMS_BASE_URL = os.getenv("LIMS_BASE_URL", "https://jsonplaceholder.typicode.com")

# Fake ERP endpoint (JSONPlaceholder)
ERP_BASE_URL = os.getenv("ERP_BASE_URL", "https://jsonplaceholder.typicode.com")

# Placeholder for future real QBench API key
API_KEY = os.getenv("QBENCH_API_KEY", None)

# REST call timeout (seconds)
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", 10))
