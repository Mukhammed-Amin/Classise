from bs4 import BeautifulSoup
import requests

def parser():
    url = "https://kupi.kg/catalog/tehnika_dlya_doma_v_bishkeke/pilesosi/?brn%5B%5D=19&p_from=6000&p_to=140000"
    respons = requests.get(url=url)
    soup = BeautifulSoup(respons.text, 'lxml')

    p_names = soup.find_all('div', class_='name')
    p_prices = soup.find_all('span', class_="price-new")

    for name, price in zip(p_names, p_prices):
        print(f'Name: {name.text} - Price: {price.text}')

parser()