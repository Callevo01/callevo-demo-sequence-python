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

# Important
The following files are important for the correct functioning of the demo:
```
.env -> Environment Variables
```
```
API_PATH=https://sandbox.callevo.net/api/v2/
APP_TOKEN=<token>
```
*NOTE: You must request the token from CallEvo Administration*

# What are we going to see in this demo?

A sequential execution of consumptions to several routes of the CallEvo **Api Restful** with the purpose of configuring everything necessary to guarantee a correct dial.

<a id="menu"></a>
General themes
|Step|Area|Action|
|---|---|---|
|1| Health | check  |
|2A| USER | Create an agent |
|2B| USER | Create an clicker |
|3A| USER | Collect agent data |
|3B| USER | Collect clicker data |
|4| TEAM | Create a team that includes the created agent and clicker users |
|5| TEAM | Collect data |
|6| PHONE | Create |
|7| CALLER ID GROUP | Create a caller ID group with the created number |
|8| RECORDINGS | Import |
|9| CAMPAIGNS | Create a campaign with the caller id group and the created recording |
|10| FILE TEMPLATE | Check if exist file template from a file to will import |
|11| IMPORTER | Upload the file containing the numbers to make the calls assigned to the campaign you have created |
|12| IMPORTER | Execute the import of the uploaded file |
|13| IMPORTER | Start the imported file|
|14| CAMPAIGN | Start |

# Where to see the code or execute it

Where
```bash
./main.py
```

Run
```
python main.py
```

