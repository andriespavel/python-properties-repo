import requests

api_key = ''
url =('https://newsapi.org/v2/everything?q=tesla&from=2026-01-05&sortBy='
      'publishedAt&apiKey='
      '4d0918385d8b40b4a693ed81a336c099')

request = requests.get(url)
content = request.text
print(content)

