import requests

url = "https://www.googleapis.com/books/v1/volumes?q=fiction"

response = requests.get(url)

print(response.status_code)

print(response.json())