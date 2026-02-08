from google import genai
client = genai.Client(api_key='AIzaSyCJc-N2D1Yf2riMY6mfCSWZEaTNLLrEHRs')
response = client.models.generate_content(
 model="gemini-2.5-flash", contents="Say hello!"
)
print(response.text)