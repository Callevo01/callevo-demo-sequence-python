# CallEvo Api RestFul Demo
### Step by step for the creation of the necessary conditions to be able to dial

Tools used in development

![](https://img.shields.io/badge/Python-3.12-blue) 

## Installation
### Option 1. Install 
```
pip install --upgrade pip
pip install -r requirements.txt
```
### Option 2. Install with python environment
```
pyhton -m venv venv 
./venv/Script/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Option 3. Use with docker
1. Clone repository
1. Install and open docker (docker desktop)
1. Open VSCode and install "Dev Container" extension.
1. Open the floder cloned in a VSCode.
1. When ask you select "Reopen a Container"
1. the first time you need to run the installation `pip install --upgrade pip` and `pip install -r requirements.txt`

# Api Documentation
### How to use this guide

First you must open the Api documentation. [`https://sandbox.callevo.net/doc/index.html#/`](https://sandbox.callevo.net/doc/index.html#//)

In the documentation it indicates how the path is defined and the requirements it has.

For this demo each path can be found in the `.src/` folder and is subdivided in groups, and they are the same as in the documentation. Ex: If the route says GET/appversion inside General Routes then the corresponding demo file is in `.src/general/get-appversion.py` or `.src/general/public/get-node_list`.

![image](./images/api-doc.jpg)

# Important
The following files are important for the correct functioning of the demo:
```
.env -> Environment Variables
```
```
API_PATH=https://sandbox.callevo.net/api/v2/
APP_TOKEN=<token>
```
# What are we going to do in this demonstration?
The steps that will be taken to get to the mark


<a id="menu"></a>
To start to dial you must following some steps:
|Step|Description|
|---|---|
|1| Health |
|2| Create a user |
|3| Collect user data by getting the `agent_code` and `agentid` field|
|4|Create a team and paste the `agent_code` into the interface field => "Agent/<agent_code>"|
|5|Collect team data by queue_id to get the `name` field, <br> Ex: `{..name: "q282fpqah33qky3s8egq90"}`|
|6|Create a phone and obtain the `phoneid` from response {message: '1852'}|
|7|Create a caller ID group with the obtained phoneIDs. After executing you can get the `groupid`|
|8|Import a recording and get the `recID` of the response {message: '100'}|
|9|Create a campaign and obtain the `camp_id`|
|10|Upload the file containing the numbers to make the calls|
|11|Import data from file uploaded.|
|12|Start file imported|
|13|Start a campaign|

