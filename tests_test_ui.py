import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.ui
def test_search_cyrillic(driver, ui_base_url):
    driver.get(ui_base_url)
    search_input = driver.find_element(By.CSS_SELECTOR, "input#find_film")
    search_input.send_keys("Интерстеллар")
    search_input.send_keys(Keys.ENTER)
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "most_popular")))
    assert "Интерстеллар" in driver.page_source

@pytest.mark.ui
def test_search_latin(driver, ui_base_url):
    driver.get(ui_base_url)
    search_input = driver.find_element(By.CSS_SELECTOR, "input#find_film")
    search_input.send_keys("Interstellar")
    search_input.send_keys(Keys.ENTER)
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "most_popular")))
    assert "Interstellar" in driver.page_source

@pytest.mark.ui
def test_search_numeric(driver, ui_base_url):
    driver.get(ui_base_url)
    search_input = driver.find_element(By.CSS_SELECTOR, "input#find_film")
    search_input.send_keys("Миссия невыполнима 7")
    search_input.send_keys(Keys.ENTER)
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "most_popular")))
    assert "film_Миссия невыполнима 7" in driver.page_source

@pytest.mark.ui
def test_search_enter_click(driver, ui_base_url):
    driver.get(ui_base_url)
    search_input = driver.find_element(By.CSS_SELECTOR, "input#find_film")
    search_input.send_keys("Интерстеллар")
    search_input.send_keys(Keys.ENTER)
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "most_popular")))
    assert "Интерстеллар" in driver.page_source
