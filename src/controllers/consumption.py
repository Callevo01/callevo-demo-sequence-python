import requests
import json
import os
import sys

from requests_toolbelt import MultipartEncoder
sys.path.insert(0, os.getcwd())
from dotenv import load_dotenv
load_dotenv()

class Consumption:
 
    def call(m="GET", path="", params=None,  headers = None, isfile = False):
        url = f'{os.getenv("API_PATH")}{path}'
        method = m.upper()
        if not headers:
            headers = {
                'Content-Type': 'application/json',
                'Authorization': f'Bearer {os.getenv("APP_TOKEN")}',
            }
        try:
            if (method=="GET"):
                response = requests.get(url, json=params, headers=headers)
            elif (method=="POST"):
                if (isfile):
                    response = requests.post(url, data=params, headers=headers)
                else:
                    response = requests.post(url, json=params, headers=headers)
            elif (method=="PUT"):
                response = requests.put(url, json=params, headers=headers)
            
            response.raise_for_status()
                    
            return response.json()
        
        except requests.exceptions.HTTPError as errorhttp:
            return {"result": "ERROR", "message":errorhttp}
        except Exception as error:
            return {"result": "ERROR", "message":error}
            
            