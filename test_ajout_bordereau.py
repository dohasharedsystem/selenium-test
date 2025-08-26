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


def test_ajout_bordereau(driver):
    wait = WebDriverWait(driver, 15)

    
    driver.get("http://emailroom.sharedsystem.com/login")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@formcontrolname='identifier']"))).send_keys("yassine")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Mot de passe']"))).send_keys("yassine1")
    driver.find_element(By.XPATH, "//button[contains(text(),'Se connecter')]").click()
    wait.until(EC.url_to_be("http://emailroom.sharedsystem.com/"))
    print("✅ Connexion réussie")

    
    driver.get("http://emailroom.sharedsystem.com/pages/add-bordereau")
    print("➡️ Page d'ajout de bordereau ouverte")

    
    reference = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@formcontrolname='bordereauRef']")))
    driver.execute_script("arguments[0].scrollIntoView(true);", reference)  # 👈 Parfois utile si l’élément est hors écran
    reference.click()
    reference.clear()
    reference.send_keys("REF-TEST-2025")

    
    date_envoi = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Sélectionner la date']")))
    date_envoi.send_keys("23/07/2025")


    
    date_reception = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//input[@placeholder='Sélectionner la date']")))[1]
    date_reception.send_keys("23/07/2025")
    
    
    type_dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Sélectionner le type']")))
    type_dropdown.click()
    type_option = wait.until(EC.presence_of_element_located((By.XPATH, "//li[@role='option' and contains(., 'Bordereau de collecte')]")))
    type_option.click()


    
    description = driver.find_element(By.XPATH, "//textarea[@formcontrolname='description']")
    description.send_keys("Test d’ajout de bordereau automatisé avec Selenium.")

    
    creer_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button//span[contains(text(),'Créer')]")))
    creer_btn.click()

    
    time.sleep(5)
    print("✅ Bordereau ajouté avec succès")
