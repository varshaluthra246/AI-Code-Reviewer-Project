from google import genai
client = genai.Client(api_key = "AIzaSyCUESvMoPdfrhrbZ2siSA2mB4viyI-saGE")
for model in client.models.list():
    print(model)