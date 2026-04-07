import requests


user_message = "Can you tell me about black holes in 3-4 lines"

request_message = {"message": user_message}

url = "http://localhost:5678/webhook-test/483d5a44-4eb5-477f-9276-017b829642dd"

response = requests.post(url, json=request_message)

print(response.status_code)

data = response.json()
print(data)

# Handle both cases
# if isinstance(data, list):
#     print(data[0].get("output"))
# else:
#     print(data.get("output"))