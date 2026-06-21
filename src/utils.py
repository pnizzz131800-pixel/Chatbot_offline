import requests 
import json 

# ====================== Main Function ======================

def call_ollama(model, prompt, stream=False): 
    url = f"http://localhost:11434/api/generate" 
    params = { 
        'model':model, 
        'prompt':prompt, 
        'stream':stream 
    } 
    payload = json.dumps(params) 
    response = requests.post(url, data=payload, headers={'Content-Type':'application/json'}) 
 
    if response.status_code != 200: 
        return None 
 
    else: 
        return response.json()['response'] 

# ====================== Test Section ======================

if __name__ == "main": 
    model = 'qwen2.5-coder:7b' 
    prompt = input("Enter Your Question: ") 
    result = call_ollama(model, prompt) 
    print(result)