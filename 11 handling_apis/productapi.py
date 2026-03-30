import requests

def fun():
    url="https://api.freeapi.app/api/v1/public/randomproducts/product/random"
    response=requests.get(url)
    data=response.json()
    if data["statusCode"]==200 and data["data"]:
        productinfo=data["data"]
        description=productinfo["description"]
        return description
    

description=fun()
print(f"Description:{description}")