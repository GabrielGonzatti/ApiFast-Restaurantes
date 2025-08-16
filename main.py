from fastapi import FastAPI, Query
import requests
app = FastAPI()


@app.get("/api/restaurantes/")
def get_restaurantes(restaurante: str = Query(None)):
    '''
    Endpoint to fetch restaurant data.
    '''
    url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json' # Endpoint for the restaurant data
    response = requests.get(url) # Fetching the data from the API

    if response.status_code == 200: # Checking if the request was successful
        data = response.json() # Parsing the JSON response
        if restaurante is None:  # Corrigido o nome da variável
            return {'Dados': data}
        dados_restaurantes = []
        for item in data:
            if item['Company'] == restaurante:
                dados_restaurantes.append({
                    'item': item['Item'],
                    'price': item['price'],
                    'description': item['description']
                })
        return {'Restaurante': restaurante, 'Cardapio': dados_restaurantes}
    else:
        return {'Error': f"Unable to fetch data, status code {response.status_code} - {response.text}"}
