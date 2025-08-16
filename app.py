import requests
import json
url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json' # Endpoint for the restaurant data
response = requests.get(url) # Fetching the data from the API

if response.status_code == 200: # Checking if the request was successful
    data = response.json() # Parsing the JSON response
    dados_restaurantes = {}
    for item in data:
        nome_do_restaurante = item['Company']
        if nome_do_restaurante not in dados_restaurantes:
            dados_restaurantes[nome_do_restaurante] = []
        dados_restaurantes[nome_do_restaurante].append({
            'item': item['Item'],
            'price': item['price'],
            'description': item['description']
        })
else:
    print(f"Error: Unable to fetch data, status code {response.status_code}")
    
for nome_do_restaurante, data in dados_restaurantes.items():
    nome_do_arquivo = f"{nome_do_restaurante}.json"
    with open(nome_do_arquivo, 'w') as arquivo_restaurante:
        json.dump(data, arquivo_restaurante, indent=4)
        
