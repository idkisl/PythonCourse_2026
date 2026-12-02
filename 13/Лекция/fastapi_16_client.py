# Сначала запустите fastapi_16.py, затем этот файл.
import requests
response = requests.get('http://127.0.0.1:8080/books', timeout=5)
print(response.status_code)
print(response.headers['Content-Type'])
print(response.json())
