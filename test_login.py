import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_login(driver):
    wait = WebDriverWait(driver, 10)

    driver.get("http://emailroom.sharedsystem.com/login")
    username = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@formcontrolname='identifier']")))
    username.send_keys("yassine")

    password = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Mot de passe']")))
    password.send_keys("yassine1")

    login_button = driver.find_element(By.XPATH, "//button[contains(text(),'Se connecter')]")
    login_button.click()

    wait.until(EC.url_to_be("http://emailroom.sharedsystem.com/"))
    assert driver.current_url == "http://emailroom.sharedsystem.com/"
    print("✅ Connexion réussie.")
