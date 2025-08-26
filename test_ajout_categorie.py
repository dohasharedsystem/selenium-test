import time

import pytest
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_ajout_categorie(driver):
    wait = WebDriverWait(driver, 15)

    # Connexion
    driver.get("http://emailroom.sharedsystem.com/login")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@formcontrolname='identifier']"))).send_keys("yassine")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Mot de passe']"))).send_keys("yassine1")
    driver.find_element(By.XPATH, "//button[contains(text(),'Se connecter')]").click()
    wait.until(EC.url_to_be("http://emailroom.sharedsystem.com/"))
    print("✅ Connexion réussie")

    driver.get("http://emailroom.sharedsystem.com/pages/catégories")
    print("➡️ Page Catégories ouverte")

    # Ajouter
    btn_ajouter = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Ajouter')]/ancestor::button")))
    btn_ajouter.click()
    print("🆕 Fenêtre d'ajout ouverte")

    
    champ_description = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@formcontrolname='categorieDescription']")))
    champ_description.send_keys("Catégorie test automatique1")

    # Activer l'interrupteur (switch)
    switch = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "p-inputswitch-slider")))
    switch.click()

    # Enregistrer
    btn_enregistrer = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Enregistrer')]/ancestor::button")))
    btn_enregistrer.click()
    print("✅ Catégorie enregistrée")

    time.sleep(3)
