import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_ajout_service(driver):
    wait = WebDriverWait(driver, 15)

    # Connexion
    driver.get("http://emailroom.sharedsystem.com/login")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@formcontrolname='identifier']"))).send_keys("yassine")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Mot de passe']"))).send_keys("yassine1")
    driver.find_element(By.XPATH, "//button[contains(text(),'Se connecter')]").click()
    wait.until(EC.url_to_be("http://emailroom.sharedsystem.com/"))
    print("Connexion réussie")

    # Aller à la page des services
    driver.get("http://emailroom.sharedsystem.com/pages/courrier_service")
    print("➡️ Page ajout service ouverte")

    #Ajouter
    wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Ajouter']"))).click()
    print("➕ Bouton Ajouter cliqué")
    
    #description
    description_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@formcontrolname='serviceDescription']")))
    description_input.clear()
    description_input.send_keys("Service Test Automatisé")

    #Direction
    direction_dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@aria-label and contains(@aria-label, 'Direction')]")))
    direction_dropdown.click()
    time.sleep(1)
    #Sélectionner option
    direction_option = wait.until(EC.presence_of_element_located((By.XPATH, "//li[@role='option']")))
    direction_option.click()
    print("🏢 Direction sélectionnée")

    # Choisir le Département
    departement_dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "(//span[@role='combobox'])[2]")))
    departement_dropdown.click()
    time.sleep(1)
    departement_option = wait.until(EC.presence_of_element_located((By.XPATH, "//li[@role='option']")))
    departement_option.click()
    print("🏬 Département sélectionné")

    #Activer/Désactiver le bouton de statut
    time.sleep(0.5)
    try:
        statut_button = driver.find_element(By.XPATH, "//span[contains(@class, 'p-inputswitch-slider')]")
        statut_button.click()
        print("🔁 Statut changé")
    except:
        print("Bouton statut non trouvé")

    #Enregistrer
    wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Enregistrer']"))).click()
    print("Enregistrement effectué")

    #Vérification
    time.sleep(2)
    print("Test ajout service terminé avec succès")
