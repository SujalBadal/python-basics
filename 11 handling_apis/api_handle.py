import requests


def fetch_content():
    url="https://api.freeapi.app/api/v1/public/randomusers/user/random"
    response=requests.get(url)#send only request to fetch data
    response_data=response.json()#store content or response thatcome into data in json form

#if response["status==200"] we can use this also 
    if response_data["success"] and "data" in response_data:
       user_data=response_data["data"]#fetch entire data
       username=user_data["login"]["username"]
       country=user_data["location"]["country"]
       return username,country
    else:
        raise Exception("Failed to fetch user data")
    
def main()    :
    try:
        username,country=fetch_content()
        print(f"Username: {username} Country:{country}")
        pass
    except Exception as e:
        print(str(e))

if __name__=="__main__"        :
    main()


#"data" inner data is actual data present in link
#"data" in response_data check data exist or not ->either true or false   
#response_data["success"] mere url me ek success key hai if it fetch than url data come