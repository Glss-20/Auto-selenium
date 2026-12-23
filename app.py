from selenium import webdriver
from selenium.webdriver import Chrome
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as EC
from time import sleep
import os

driver = webdriver.Chrome()
driver.get("https://automationexercise.com")
wait = WebDriverWait(driver, 30)


# REMOVER PROPAGANDAS
driver.execute_cdp_cmd(
    "Network.setBlockedURLs",
    {
        "urls": [
            "*://*.doubleclick.net/*",
            "*://googleads.g.doubleclick.net/*",
            "*://*.googlesyndication.com/*",
            "*://pagead2.googlesyndication.com/*",
            "*://workspace.google.com*",
            "*://store.steampowered.com*",
            "*://auth.hbomax.com*"
        ]
    }
)
driver.execute_cdp_cmd("Network.enable", {})


try:
    elemento = EC.presence_of_element_located((By.ID, "header"))
    driver.find_element(By.XPATH, '/html/body/header/div/div/div/div[2]/div/ul/li[4]/a').click()

    nome_usuario = 'Gabriel'
    email_usuario = 'gabriel@hotmaiLLL'
    driver.find_element(By.XPATH, '/html/body/section/div/div/div[3]/div/form/input[2]').send_keys(nome_usuario)
    driver.find_element(By.XPATH, '/html/body/section/div/div/div[3]/div/form/input[3]').send_keys(email_usuario)
    sleep(3)
    driver.find_element(By.XPATH, '/html/body/section/div/div/div[3]/div/form/button').click()


    driver.find_element(By.XPATH, '/html/body/section/div/div/div/div[1]/form/div[1]/div[1]/label/div/span/input').click()
    driver.find_element(By.XPATH, '/html/body/section/div/div/div/div[1]/form/div[4]/input').send_keys('123')
    driver.find_element(By.XPATH, '/html/body/section/div/div/div/div[1]/form/div[6]/div/span/input').click()

    Select(driver.find_element(By.XPATH, '/html/body/section/div/div/div/div[1]/form/div[5]/div/div[1]/div/select')).select_by_visible_text('24')
    Select(driver.find_element(By.XPATH, '/html/body/section/div/div/div/div[1]/form/div[5]/div/div[2]/div/select')).select_by_visible_text('April')
    Select(driver.find_element(By.XPATH, '/html/body/section/div/div/div/div[1]/form/div[5]/div/div[3]/div/select')).select_by_visible_text('2006')
    driver.find_element(By.CSS_SELECTOR, '#first_name').send_keys('gabriel')
    driver.find_element(By.CSS_SELECTOR, '#last_name').send_keys('a')
    driver.find_element(By.CSS_SELECTOR, '#address1').send_keys('a')
    driver.find_element(By.CSS_SELECTOR, '#state').send_keys('a')

    driver.find_element(By.CSS_SELECTOR, '#city').send_keys('a')
    Select(driver.find_element(By.CSS_SELECTOR, '#country')).select_by_visible_text('India')
    driver.find_element(By.CSS_SELECTOR, '#zipcode').send_keys('1')
    driver.find_element(By.CSS_SELECTOR, '#mobile_number').send_keys('1')
    a = wait.until(EC.element_to_be_clickable((By.XPATH, '/html/body/section/div/div/div/div[1]/form/button')))
    a.click()

    text = driver.find_element(By.XPATH, '//*[@id="form"]/div/div/div/h2/b').text
    assert text == "ACCOUNT CREATED!"
    driver.find_element(By.XPATH, '//a[.="Continue"]').click()
    
    # Deletar conta
    driver.find_element(By.XPATH, '/html/body/header/div/div/div/div[2]/div/ul/li[5]/a').click()
    text = driver.find_element(By.XPATH, '//*[@id="form"]/div/div/div/h2/b').text
    assert text == "ACCOUNT DELETED!"
    driver.find_element(By.XPATH, '//a[@data-qa="continue-button"]').click()
    
    print("Teste concluido, conta deletada!")

except Exception as error:
    print("Erro: ", error)

