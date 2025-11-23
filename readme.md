# EVADE CLOUDFLARE

[By JATE](https://github.com/jate17)

[jate.wtf](https://jate.wtf/posts/evade-cloudflare/)

Questo esempio permette di scaricare in maniera massiccia file PDF, si potrebbe applicare ad altre necessità.

#### Versione di Selenium ChromeDriver modificata utile per evitare rilevamenti

```python

import undetected_chromedriver as uc

```

#### Opzione che permette di impostare navigator.webdriver su undefined

```text
--disable-blink-features=AutomationControlled
```

#### Estrazione dei cookie dal driver

```python
cookies = driver.get_cookies()
```

#### Trasferisco i cookies ottenuti dal driver alla sessione requests

```python
session = requests.Session()
for cookie in cookies:
    session.cookies.set(cookie['name'], cookie['value'])
```

#### Uso return navigator.userAgent (JS) per ottenere lo stesso user-agent da riutilizzare nelle request

```python
headers = {
    'User-Agent': driver.execute_script("return navigator.userAgent")
}
```
