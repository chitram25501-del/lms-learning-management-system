import requests
import json

# Create sample data
response = requests.post('http://localhost:5000/create-sample-data')
print(response.status_code)
print(response.json())
