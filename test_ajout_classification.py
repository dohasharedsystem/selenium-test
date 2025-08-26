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

def test_ajout_classification(driver):
    wait = WebDriverWait(driver, 15)

    # Connexion
    driver.get("http://emailroom.sharedsystem.com/login")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@formcontrolname='identifier']"))).send_keys("yassine")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Mot de passe']"))).send_keys("yassine1")
    driver.find_element(By.XPATH, "//button[contains(text(),'Se connecter')]").click()
    wait.until(EC.url_to_be("http://emailroom.sharedsystem.com/"))
    print("✅ Connexion réussie")

    driver.get("http://emailroom.sharedsystem.com/pages/gestion-classification")
    print("➡️ Page gestion classification ouverte")

    # Cliquer sur le bouton 'Ajouter'
    wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Ajouter']"))).click()
    print("➕ Bouton Ajouter cliqué")

    # Remplir le champ Thème
    theme_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@formcontrolname='classificationType']")))
    theme_input.clear()
    theme_input.send_keys("Classification Test Automatisée")
    print("✏️ Thème rempli")

    # Activer/Désactiver le statut
    try:
        statut_button = driver.find_element(By.XPATH, "//span[contains(@class, 'p-inputswitch-slider')]")
        statut_button.click()
        print("🔁 Statut changé")
    except:
        print("⚠️ Bouton statut non trouvé")

    # Cliquer sur 'Enregistrer'
    wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Enregistrer']"))).click()
    print("💾 Enregistrement effectué")

    # Vérification visuelle ou délai court
    time.sleep(2)
    print("✅ Test ajout classification terminé avec succès")
