import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_modifier_categorie():
    # Initialisation du navigateur
    service = Service()
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:
        # Étape 1 : Connexion
        driver.get("http://emailroom.sharedsystem.com/login")
        wait.until(EC.presence_of_element_located((By.XPATH, "//input[@formcontrolname='identifier']"))).send_keys("yassine")
        driver.find_element(By.XPATH, "//input[@placeholder='Mot de passe']").send_keys("yassine1")
        driver.find_element(By.XPATH, "//button[contains(., 'Se connecter')]").click()

        # Étape 2 : Attendre que l’URL soit la page d'accueil après connexion
        wait.until(EC.url_to_be("http://emailroom.sharedsystem.com/"))

        # Étape 3 : Accéder à la page des catégories
        driver.get("http://emailroom.sharedsystem.com/pages/category")

        # Étape 4 : Cliquer sur le bouton de modification de la catégorie "ATTESTATION"
        # On suppose que le bouton Modifier est dans la même ligne que la description
        time.sleep(2)
        rows = driver.find_elements(By.TAG_NAME, "tr")
        for row in rows:
            if "ATTESTATION" in row.text:
                modifier_btn = row.find_element(By.XPATH, ".//button[contains(., 'Modifier')]")
                modifier_btn.click()
                break

        # Étape 5 : Modifier la description
        input_description = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Name']")))
        input_description.clear()
        input_description.send_keys("ATTESTATIONN")

        # Étape 6 : Cliquer sur le bouton "Enregistrer"
        enregistrer_btn = driver.find_element(By.XPATH, "//button[contains(., 'Enregistrer')]")
        enregistrer_btn.click()

        # Pause pour vérifier le résultat visuellement (optionnel)
        time.sleep(3)

    finally:
        driver.quit()
