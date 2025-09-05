import os
import sys
import base64
from requests_toolbelt import MultipartEncoder
sys.path.insert(0, os.getcwd())
from dotenv import load_dotenv
load_dotenv()
import random

from src.controllers.consumption import Consumption

if __name__ == "__main__":
    number = random.randint(1111,9999)
    
    print("--------------------- BEGIN --------------------")
    prefix_test = f"T{number}"
    print (f"The key is {prefix_test}")
    print("---------------------1. CHECK HEALTH ------------------------")
    method = "GET"
    path = "public/health"
    response = Consumption.call(method,path, None)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
    
    print(response)
    print("OK")
    
    print("---------------------2A. CREATE USER - ADMIN ------------------------")
    method = "POST"
    path = "user"
    params = {
        "fullname": f"Admin{prefix_test}",
        "email": f"admin{prefix_test}@demo.com",
        "usertype": 1,  # Agent - 27 / Clicker - 30
        "language": "en",
    }
    response = Consumption.call(method,path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    iduser_agent = int(response["message"])
    print(f"Admin{prefix_test}")
    print("OK")
    
    print("---------------------2A. CREATE USER - AGENT ------------------------")
    method = "POST"
    path = "user"
    params = {
        "fullname": f"Agent{prefix_test}",
        "email": f"agent{prefix_test}@demo.com",
        "usertype": 27,  # Agent - 27 / Clicker - 30
        "language": "en",
    }
    response = Consumption.call(method,path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    iduser_agent = int(response["message"])
    print(f"Agent{prefix_test}")
    print("OK")
    
    print("---------------------2B. CREATE USER - CLICKER ------------------------")
    method = "POST"
    path = "user"
    params = {
        "fullname": f"Clicker{prefix_test}",
        "email": f"agent{prefix_test}@demo.com",
        "usertype": 30,  # Agent - 27 / Clicker - 30
        "language": "en",
    }
    response = Consumption.call(method,path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    iduser_clicker = int(response["message"])
    
    print(f"Clicker{prefix_test}")
    print("OK")
    
    print("---------------------3A. COLLECT DATA - AGENT ------------------------")
    method = "GET"
    action = "users"
    path = f"{action}/{iduser_agent}"
    params = None
    response = Consumption.call(method,path, None)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    # print(response)
    data = response["data"][action][0]
    agent_agentid     = data["agent"]["agentid"]
    agent_agent_code  = data["agent"]["agent_code"]
    print("OK")
    
    print("---------------------3B. COLLECT DATA - CLICKER ------------------------")
    method = "GET"
    action = "users"
    path = f"{action}/{iduser_clicker}"
    params = None
    response = Consumption.call(method,path, None)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    # print(response)
    data = response["data"][action][0]
    clicker_agentid     = data["agent"]["agentid"]
    clicker_agent_code  = data["agent"]["agent_code"]
    print("OK")

    print("---------------------4. SAVE TEAM NAME ------------------------")
    team_name = f"TeamTest{prefix_test}"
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
                "agentid": agent_agentid,    
                "queue_name": team_name ,
                "interface": f"Agent/{agent_agent_code}",
            },
            {
                "agentid": clicker_agentid,    
                "queue_name": team_name ,
                "interface": f"Clicker/{clicker_agent_code}",
            },
        ]
    }
    response = Consumption.call(method,path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    teamid = int(response["message"])
    
    print(team_name)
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
        "phone": f"2136091791",
        "active": 1,
        "description":  f'Phone Demo{prefix_test}',
    }
    response = Consumption.call(method,path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    phoneid = int(response["message"])
    
    print(params["phone"])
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
    
    print(params["group_name"])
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
        
    print(params["recName"])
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
    
    print(params["camp_name"])
    print("OK")
    
    print("--------------------- 10. GET A FILE TEMPLATE ID FROM A FILE  ------------------------")
    method = "GET"
    action = "file_templates"
    path = f"{action}"
    params = None
    
    file_header = ""
    file_name = "import_pool2.csv"
    file_path = f'{sys.path[0]}/files/{file_name}'
    
    if os.path.exists(file_path):
        with open(file_path, 'r') as file:
            for line in file:
                fheader = line.split("\r\n")
                file_header = fheader[0]
                break
    
    file_header = file_header.encode("ascii")
    file_header = base64.b64encode(file_header)
    file_header = file_header.decode("ascii")
    params = {"file_header": file_header}

    response = Consumption.call(method, path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
    
    templateID = None
    if response["result"] == "OK":
        if response["data"] != {}:
            templateID = response["data"][action][0]["id"]
            
    print(file_name)
    print("OK")
    
    print("--------------------- 11. UPLOAD A POOL FILE  ------------------------")
    method = "POST"
    action = "pool"
    path = f"{action}"
    params = {
        "poolname": f"Example {prefix_test}",
        "camp_id": str(camp_id),
        "allow_duplicate": "n",
        "randomize": "y",
        "CleanOld": "0",
        "prefixlen": "3",
        "templateid": str(templateID)
    }

    headers = {  
        'Content-Type': '',
        'Authorization': f'Bearer {os.getenv("APP_TOKEN")}',
    }
    
    poolID = None
    
    if os.path.exists(file_path):
        with open(file_path, 'rb') as file:
            fields = {'filecontent': (file_path, file, 'text/plain')}
            if params:
                fields.update(params)

            encoder = MultipartEncoder(fields=fields)
            headers['Content-Type'] =  encoder.content_type
            
            response = Consumption.call(method, path, encoder, headers, True)
            if response["result"] != "OK":
                print("ERROR", response)
                exit()
                
            poolID = int(response["message"])
    else:
        print(f"File '{file_path}' does not exist.") 
        sys.exit(1)
        
    print(params["poolname"])
    print("OK")
    
    print("--------------------- 12. IMPORT DATA FROM A FILE --------------------")
    method = "POST"
    action = "file_import"
    path = f"{action}/{poolID}"
    params = None
    response = Consumption.call(method,path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    print("OK")
    
    print("--------------------- 13. START THE IMPORTED FILE --------------------")
    method = "POST"
    action = "start_pool"
    path = f"{action}/{poolID}"
    params = None
    response = Consumption.call(method,path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
        
    print(response)
    print("OK")
    
    
    print("--------------------- 14. CREATE A EXTERNAL SCRIPT PROJECT ------------------------")
    method = "POST"
    action = "uiproject"
    path = f"{action}"
    
    project_name = f"Script {prefix_test}"
    callpath = f"script_{prefix_test}_folder".lower()
    
    params = {
        "projectname":  project_name,
        "camp_id": camp_id,
        "callpath": callpath,
    }
    
    print(params)
    
    headers = {  
        'Content-Type': '',
        'Authorization': f'Bearer {os.getenv("APP_TOKEN")}',
    }
    
    response = Consumption.call(method, path, params)
    if response["result"] != "OK":
        print("ERROR", response)
        exit()
    
    print("result", response)
    projectID = None
    if response["result"] == "OK":
        projectID = response["message"]
        
    print("Project ID", projectID)
    
    print("--------------------- 15. IMPORT EXTERNAL SCRIPT PAGE ------------------------")
    file_name = "external_script.html"
    method = "POST"
    action = "uiscript"
    path = f"{action}"
    
    headers = {  
        'Content-Type': '',
        'Authorization': f'Bearer {os.getenv("APP_TOKEN")}',
    }
    
    params = {
        "scriptid": -1,
        "projectid": projectID ,
        "title":  f"{project_name} Page 1"  ,
        "description": f"{project_name} page1 description"  ,
        "parameterlist": f"{callpath}/page1",
        "alert_text": "let intro=false; if (house=='alone'){ intro=false; }",
        "logic_code": "let intro=false; if (house=='alone'){ intro=true; }",
        "html_src": ""
    }
    
    file_path = f'{sys.path[0]}/files/{file_name}'
    if os.path.exists(file_path):
        with open(file_path, 'r') as file:
            file_content = file.read()
            string_bytes = file_content.encode('utf-8') 
            encoded_bytes = base64.b64encode(string_bytes)
            file_base64 = encoded_bytes.decode('utf-8')
            # print(file_base64)
            params["html_src"] = file_base64
            
            response = Consumption.call(method, path, params)
            if response["result"] != "OK":
                print("ERROR", response)
                exit()
                
    else:
        print(f"File '{file_path}' does not exist.") 
        sys.exit(1)
    
    print (response)
    print("OK")

    print("--------------------- END --------------------")
    
    
    
    
    
    
    
    
    
    


    
    
    
    
    
