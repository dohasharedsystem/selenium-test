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


def test_ajout_direction(driver):
    wait = WebDriverWait(driver, 15)

    # Connexion
    driver.get("http://emailroom.sharedsystem.com/login")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@formcontrolname='identifier']"))).send_keys("yassine")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Mot de passe']"))).send_keys("yassine1")
    driver.find_element(By.XPATH, "//button[contains(text(),'Se connecter')]").click()
    wait.until(EC.url_to_be("http://emailroom.sharedsystem.com/"))
    print("✅ Connexion réussie")

    driver.get("http://emailroom.sharedsystem.com/pages/direction")
    print("➡️ Page ajout direction ouverte")

    wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Ajouter']"))).click()
    print("➕ Bouton Ajouter cliqué")

    description_input = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//input[@formcontrolname='directionDescription']")))
    description_input.clear()
    description_input.send_keys("Direction Test Automatisée")
    print("📝 Description saisie")

    format_input = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//input[@formcontrolname='directionFormatRef']")))
    format_input.clear()
    format_input.send_keys("FORMAT-123")
    print("🔤 Format saisi")

    try:
        statut_button = driver.find_element(By.XPATH, "//span[contains(@class, 'p-inputswitch-slider')]")
        statut_button.click()
        print("✅ Statut activé/désactivé")
    except:
        print("⚠️ Bouton statut non trouvé")

    wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Enregistrer']"))).click()
    print("💾 Direction enregistrée")

    time.sleep(2)
    print("✅ Test ajout direction terminé avec succès")
