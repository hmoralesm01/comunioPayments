import requests
import json

class User():
     def __init__(self, idUser, name, points):
        self.idUser = idUser
        self.name = name
        self.points = points
     

headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

session = requests.Session()
liga = None
rewardPerPoint = 100000

def login():
    token = ""
    url = "https://www.comunio.es/api/login"

    payload = {
        "username": "",
        "password": ""
    }

    resp = session.post(url, json=payload, headers=headers)
    if resp.status_code == 200:
        data = json.loads(resp.text)
        token = data['access_token']

    else:
        print("Error al hacer login")
    print(token)
    return token

def getUsers(token=""):
    #otrafuncion equipos
        global liga
        urlEquipos = f"https://www.comunio.es/api/communities/{int(liga)}/standings?period=matchday&wpe=true"
        users = []
        if token != "":
            global headers

            headers = {
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
            "Authorization": f"Bearer {token}"
            }
                
            resp = session.get(url=urlEquipos, headers=headers)
            data = json.loads(resp.text)

            for item in data["items"]:
                u= User(idUser=int(item["_embedded"]["user"]["id"]), name=str(item["_embedded"]["user"]["name"]), points=str(item["lastPoints"]).strip())
                u.points = 0 if u.points == "-" else u.points
                users.append(u)
                print(f"{u.idUser}, {u.name.strip()},{u.points}")

        else:
            print("Error al sacar el token")

        return users

def singlePayment(userToPay=None, amount=0, userName=None):
    if userToPay != None:
        payload = {"amount":amount,
                   "reason":"jornada"
                   }
        url = f"https://www.comunio.es/api/communities/{int(liga)}/users/{userToPay}/penalties"
        session.post(url, json=payload, headers=headers)
    else:
         print(f"No se pudo pagar al equipo {userName}")


def makePayments(users=None):
    if users != None:
        y = len(users)-1
        for n in range(len(users)):
            money = int(users[y].points)*rewardPerPoint
            singlePayment(userToPay=users[n].idUser, amount=money, userName=users[n].name)
            print(f"usuario {users[n].idUser} ha cobrado {money}")
            y -=1

def getComunity(token):
    #otrafuncion equipos
    urlLiga = "https://www.comunio.es/api/"
    if token != "":
        global headers
        global liga

        headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Authorization": f"Bearer {token}"
        }
            
        resp = session.get(url=urlLiga, headers=headers)
        data = json.loads(resp.text)

        liga = int(str(data["community"]["id"]).strip())
    else:
        print("Error al obtener id liga")

     
token = login()
getComunity(token=token)
teams = getUsers(token=token)
makePayments(teams)

"""
p = []
for n in range(10):
    us = User(n,str(n), n)
    p.append(us)
makePayments(p)
"""