from bs4 import BeautifulSoup
import requests

def parsing_kupi():
    url = "https://kupi.kg/catalog/tehnika_dlya_doma_v_bishkeke/pilesosi/?brn%5B%5D=19&p_from=6000&p_to=140000"
    response = requests.get(url=url)
    soup = BeautifulSoup(response.text, 'lxml')

    pylesos_names = soup.find_all('div', class_ = "name")
    pylesos_prices = soup.find_all('span', class_ = "price-new")

    for name, price in zip(pylesos_names, pylesos_prices):
        print(f"{name.text} - {price.text}")

parsing_kupi()