import requests

def download_decp():
    url = "https://www.data.gouv.fr/api/1/datasets/5cd57bf68b4c4179299eb0e9/"
    response = requests.get(url)
    data = response.json()
    
    for resource in data['resources']:
        if resource['title'] == 'decp-2024.json':
            file_url = resource['url']
            print("Téléchargement depuis :", file_url)
            
            r = requests.get(file_url)
            with open('data/raw/decp-2024.json', 'wb') as f:
                f.write(r.content)
            
            print("Téléchargement terminé !")

download_decp()