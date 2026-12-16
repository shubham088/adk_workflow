from dotenv import load_dotenv
import os
import requests

def get_api_key():
    load_dotenv()
    return os.getenv('WEATHER_API_KEY')


def weather_check(location:str):
    '''
    This function takes in a city name as location and returns a response 
    in json format which contains current weather details .

    ex : curl "https://api.weatherapi.com/v1/current.json?key={API_KEY}&q={location}"
    '''

    WEATHER_API_KEY = get_api_key()
    # print(WEATHER_API_KEY)
    url = "https://api.weatherapi.com/v1/current.json?key={}&q={}".format(WEATHER_API_KEY, location)

    resp = requests.get(url)
    # print(resp.json())
    return resp.json()


# weather_check('Bangalore')