import time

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


def test_ajout_canaux(driver):
    wait = WebDriverWait(driver, 15)

    
    driver.get("http://emailroom.sharedsystem.com/login")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@formcontrolname='identifier']"))).send_keys("yassine")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Mot de passe']"))).send_keys("yassine1")
    driver.find_element(By.XPATH, "//button[contains(text(),'Se connecter')]").click()
    wait.until(EC.url_to_be("http://emailroom.sharedsystem.com/"))
    print("✅ Connexion réussie")

    
    driver.get("http://emailroom.sharedsystem.com/pages/canaux")
    print("➡️ Page des canaux ouverte")

    
    btn_ajouter = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Ajouter']/parent::button")))
    btn_ajouter.click()
    print("➕ Bouton 'Ajouter' cliqué")

    
    champ_description = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@formcontrolname='CanauxDescription']")))
    driver.execute_script("arguments[0].scrollIntoView(true);", champ_description)
    champ_description.clear()
    champ_description.send_keys("Canal Test Automatisé")

    print("✍️ Description remplie")

    
    statut_switch = wait.until(EC.element_to_be_clickable((By.XPATH, "//p-inputswitch")))
    statut_switch.click()
    print("🔘 Statut activé")

    
    btn_enregistrer = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Enregistrer']/parent::button")))
    btn_enregistrer.click()
    print("💾 Canal enregistré avec succès")

    # visualisation
    time.sleep(3)
