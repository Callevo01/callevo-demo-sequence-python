import requests
import json
import os
import sys

from requests_toolbelt import MultipartEncoder
sys.path.insert(0, os.getcwd())
from dotenv import load_dotenv
load_dotenv()

from src.controllers.consumption import Consumption


if __name__ == "__main__":
    print("--------------------- CONFIG ------------------------")
    prefix_test = 1961
    user_name = f"Agent{prefix_test}"
    user_email = f"agent{prefix_test}@demo.com"
    team_name = f"TeamTest{prefix_test}"
    phone = "720123456789"
    phone_description = f'Phone Demo{prefix_test}'
    
    
    print("---------------------1. CHECK HEALTH ------------------------")
    method = "GET"
    path = "public/health"
    response = Consumption.call(method,path, None)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
    
    print("OK")
    
    print("---------------------2. CREATE USER  ------------------------")
    method = "POST"
    path = "user"
    params = {
        "fullname": user_name,
        "email": user_email,
        "usertype": 27,
        "language": "en",
    }
    response = Consumption.call(method,path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    iduser = int(response["message"])
    print("OK")
    
    if (iduser<=0):
        print("ERROR userID invalid or not exists")
        exit()
    
    print("---------------------3. GET AGENT CODE ------------------------")
    method = "GET"
    action = "users"
    path = f"{action}/{iduser}"
    params = None
    response = Consumption.call(method,path, None)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    # print(response)
    data = response["data"][action][0]
    tenantid    = data["tenantid"]
    agentid     = data["agent"]["agentid"]
    agent_code  = data["agent"]["agent_code"]
    email       = data["email"]
    fullname    = data["fullname"]
    print("OK")

    print("---------------------4. GET TEAM NAME ------------------------")
    method = "POST"
    action = "team"
    path = f"{action}"
    params = {
        "record": { 
            "name": team_name ,
            "team_name": team_name ,
        },
        "queue_member_table": [
            {
                "agentid": agentid,    
                "queue_name": team_name ,
                "interface": f"Agent/{agent_code}",
            },
        ]
    }
    response = Consumption.call(method,path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    teamid = int(response["message"])
    print("OK")
    
    
    print("---------------------5. GET TEAM DATA ID ------------------------")
    method = "GET"
    action = "teams"
    path = f"{action}/{teamid}"
    params = None
    response = Consumption.call(method,path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    data = response["data"][action][0]
    queueid = data["queueid"]
    queue_name = data["name"]
    print("OK")
    
    
    
    print("---------------------6. SAVE A PHONE NUMBER ------------------------")
    method = "POST"
    action = "phone"
    path = f"{action}"
    params =  {
        "phone": phone,
        "active": 1,
        "description": phone_description,
    }
    response = Consumption.call(method,path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    phoneid = int(response["message"])
    print("OK")
    
    
    print("---------------------7. CREATE A CALLERID GROUP ------------------------")
    method = "POST"
    action = "caller_id_group"
    path = f"{action}"
    params =  {
        "group_name": F"Demo Group {prefix_test}",
        "camp_id": 0,
        "phone": [
            { "phoneid": phoneid },
        ]
    }
    response = Consumption.call(method,path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    calleridgroupid = int(response["message"])
    print("OK")
    
    
    print("---------------------8. IMPORT A RECODING FILE------------------------")
    file_name = "test1.wav"
    method = "POST"
    action = "systemrecording"
    path = f"{action}"
    
    params = {
        "recName": f"Test {prefix_test}" ,
    }
    
    headers = {  
        'Content-Type': '',
        'Authorization': f'Bearer {os.getenv("APP_TOKEN")}',
    }
    
    recID = None
    
    file_path = f'{sys.path[0]}/files/{file_name}'
    if os.path.exists(file_path):
        with open(file_path, 'rb') as wav_file:
            fields = {'filecontent': (file_path, wav_file, 'audio/wave')}
            if params:
                fields.update(params)

            encoder = MultipartEncoder(fields=fields)
            headers['Content-Type'] =  encoder.content_type
            
            response = Consumption.call(method, path, encoder, headers, True)
            if response["result"] != "OK":
                print("ERROR", response)
                exit()
                
            recID = int(response["message"])
    else:
        print(f"File '{file_path}' does not exist.") 
        sys.exit(1)
        
    print("OK")
    
    print("---------------------9. CREATE A CAMPAIGN ------------------------")
    method = "POST"
    action = "campaign"
    path = f"{action}"
    params =  {
        "camp_id": -1,
        "camp_name": f"Campaign {prefix_test}",
        "camp_description": f"Demostration Campaign {prefix_test}",
        "camp_type": "CL",
        "dropcb": "y",
        "timezones": "n",
        "recordings": 1,
        "groupid": calleridgroupid,
        "didrotation": 2,
        "queue_name": queue_name,
        "initialrecordID": recID,
        "finalrecordID": recID,
    }
    response = Consumption.call(method,path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    camp_id = int(response["message"])
    print("OK")
    
    
    
    


    
    
    
    
    
