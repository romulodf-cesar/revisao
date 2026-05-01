#Geolocalização
from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="hello_world_geopy")


endereco = "Ceilândia,Expansão do Setor O, Brasília, Distrito Federal, Brasil"

location = geolocator.geocode(endereco)

if location:
    print(location.address)
    print((location.latitude, location.longitude))
else:
    print("Endereço não encontrado.")