from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

@given('que eu estou na página inicial do Google')
def step_impl(context):
    context.driver.get('https://www.google.com')
    # Aceitar cookies se necessário (ajuste o seletor conforme necessário)
    try:
        accept_button = context.driver.find_element(By.ID, 'L2AGLb')
        accept_button.click()
    except:
        pass

@when('eu pesquiso por "{termo_pesquisa}"')
def step_impl(context, termo_pesquisa):
    search_box = context.driver.find_element(By.NAME, 'q')
    search_box.send_keys(termo_pesquisa)
    search_box.send_keys(Keys.RETURN)

@then('devo ver resultados relacionados à minha pesquisa')
def step_impl(context):
    # Aguarda um momento para a página carregar completamente
    time.sleep(2)
    # Verifica se existem resultados na página
    resultados = context.driver.find_elements(By.XPATH, "//div[@id='search']//h3")
    assert len(resultados) > 0, "Nenhum resultado encontrado"
