import undetected_chromedriver as uc
import time
import requests
from urllib.parse import unquote

#Prescrape dei vari link della pagina target
links = []

#Endopoint per ottenere i cookie
url = "https://example.com"

def main():
    options = uc.ChromeOptions()
    options.add_argument('--disable-blink-features=AutomationControlled')

    driver = uc.Chrome(options=options)

    driver.get(url)
    # Modificare in base alla latenza e all'uso di proxy/VPN
    time.sleep(30)

    cookies = driver.get_cookies()

    session = requests.Session()
    for cookie in cookies:
        session.cookies.set(cookie['name'], cookie['value'])

    headers = {
        'User-Agent': driver.execute_script("return navigator.userAgent")
    }

    for link in links:
        print(f"[/] Scaricando: {link}")
        response = session.get(link, headers=headers, timeout=60)

        if response.status_code == 200:
            #per ottenere il nome pulito inserire la parte del url che compone url del PDF
            fn = unquote(link.replace("",""))
            with open(f"./books/{fn}", "wb") as f:
                f.write(response.content)
            print(f"[*] PDF scaricato: {fn}")
        else:
            print(f"[-] Errore: {response.status_code}")

    driver.quit()





if __name__ == "__main__":
    main()





