import requests
URL = 'https://www.cbr.ru/currency_base/daily/'
from bs4 import BeautifulSoup
def get_currency_rate(code):
    response = requests.get(URL)
    response.raise_for_status()
    soup = BeautifulSoup(response.content, 'html.parser')
    rows = soup.find_all('tr')
    for row in rows:
        columns = row.find_all('td')
        if len(columns) == 5:
            currency_code = columns[1].text.strip()
            rate = columns[4].text.strip().replace(',', '.')
            if currency_code == code.upper():
                return float(rate)
    return None
if __name__ == "__main__":
    code = input("Введите код валюты (USD, EUR, GBP, CNY...): ")
    rate = get_currency_rate(code)
    if rate:
        print(f"Курс {code.upper()} составляет {rate} руб.")
    else:
        print("Валюта не найдена.")
