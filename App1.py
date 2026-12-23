import pandas as pd

from selenium.webdriver import Chrome 
from selenium.webdriver.chrome.options import Options

from time import sleep

options = Options()
options.add_experimental_option('detach', True) #Para a a variável driver abrir e manter aberto a página

driver = Chrome(options=options)
driver.get('https://books.toscrape.com/')

dados = {
    "categoria": [],
    "titulo": [],
    "preco": []
}

elementos = driver.find_elements('css selector', '#default > div > div > div > aside > div.side_categories > ul > li > ul > li > a')

urls = [elemento.get_attribute('href') for elemento in elementos] # Pega todas as CATEGORIAS
print(f"{urls}\n")

for url in urls[:2]: # Percorre cada página das CATEGORIAS
    driver.get(url)
    sleep(1)

    categoria = driver.find_element('css selector', '#default > div > div > div > div > div.page-header.action > h1') # Pega o título da CATEGORIA de cada categoria
    categoria = categoria.text
    print(categoria)
    

    livros = driver.find_elements('css selector', '#default > div > div > div > div > section > div:nth-child(2) > ol > li') # Pega o conteúdo de cada livro
    for livro in livros:
        titulo = livro.find_element('css selector', 'article > h3 > a')
        preco = livro.find_element('css selector', 'article > div.product_price > p.price_color')   
        titulo = titulo.get_attribute('title')
        preco = float(preco.text.removeprefix('£'))

        print(titulo)
        print(preco)

        dados['categoria'].append(categoria)
        dados['titulo'].append(titulo)
        dados['preco'].append(preco)

print(dados)

df = pd.DataFrame(dados)
df.to_excel('livros.xlsx', index=False)