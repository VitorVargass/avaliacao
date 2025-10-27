import pandas as pd 
from pymongo import MongoClient

dadosCarro = {
    "Carro": ["Onix", "Polo",  "Sandero", "Fiesta", "City" ],
    "Cor": ["Prata", "Branco", "Prata", "Vermelho", "Preto" ],
    "Montadora": ["Chevrolet", "Volkswagen", "Renault", "Ford", "Honda"],
}

dadosMontadora = {
    "Montadora": [ "Chevrolet", "Volkswagen", "Renault", "Ford", "Honda"],
    "Pais": [ "EUA", "Alemanhã", "França", "EUA", "Japão"],
}


dfCarro = pd.DataFrame(dadosCarro)
dfMontadora = pd.DataFrame(dadosMontadora)
print(dfCarro,"\n\n", dfMontadora)

conexaoDB = MongoClient('mongodb://localhost:27017')

db = conexaoDB.get_database('avaliacao')
collectionCar = db.get_collection('Carros')
collectionMontadora = db.get_collection('Montadoras')

collectionCar.delete_many({})
collectionMontadora.delete_many({})

collectionCar.insert_many(dfCarro.to_dict("records"))
collectionMontadora.insert_many(dfMontadora.to_dict("records"))
