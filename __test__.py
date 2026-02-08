import requests;

response = requests.get('https://api.imgflip.com/get_memes')
response_json = response.json()
print(response_json["success"]) # was it successful?
