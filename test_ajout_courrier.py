import os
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

def test_ajout_courrier(driver):
    wait = WebDriverWait(driver, 15)

    # Étape 1 : Connexion
    driver.get("http://emailroom.sharedsystem.com/login")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@formcontrolname='identifier']"))).send_keys("yassine")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Mot de passe']"))).send_keys("yassine1")
    driver.find_element(By.XPATH, "//button[contains(text(),'Se connecter')]").click()
    wait.until(EC.url_to_be("http://emailroom.sharedsystem.com/"))
    assert driver.current_url == "http://emailroom.sharedsystem.com/"
    print("✅ Connexion réussie")

    # Étape 2 : Accès à la page d’ajout
    driver.get("http://emailroom.sharedsystem.com/pages/create-mail")
    print("➡️ Page d'ajout ouverte")

    # Étape 3 : Sélection de la nature du courrier (Courrier Départ)
    nature_dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@role='combobox' and contains(text(),'Courrier Arrivé')]")))
    nature_dropdown.click()
    time.sleep(1)

    options = driver.find_elements(By.XPATH, "//li")
    print("🔽 Options disponibles dans le menu Nature :")
    for opt in options:
        print("➡️", opt.text.strip())
        if "Départ" in opt.text:
            opt.click()
            print("✅ Option 'Départ' sélectionnée")
            break
    else:
        raise Exception("❌ L'option 'Départ' n'a pas été trouvée dans la liste.")

    # Expéditeur
    expediteur_dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Sélectionner Expéditeur']")))
    expediteur_dropdown.click()
    option_expediteur = wait.until(EC.element_to_be_clickable((By.XPATH, "//li[contains(text(),'Administration')]")))
    option_expediteur.click()

    # Objet
    objet_input = driver.find_element(By.ID, "courrierSujet")
    objet_input.send_keys("Test courrier automatisé")

    # Destinataire
    destinataire = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@class='tree-select-trigger open']")))
    destinataire.click()
    direction = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Direction Générale')]")))
    direction.click()

    # Type
    type_dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Neutre']")))
    type_dropdown.click()
    option_type = wait.until(EC.element_to_be_clickable((By.XPATH, "//li[@aria-label='Confidentiel']")))
    option_type.click()

    # Catégorie
    categorie_dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Sélectionner la categorie']")))
    categorie_dropdown.click()
    option_categorie = wait.until(EC.element_to_be_clickable((By.XPATH, "//li[contains(text(),'Facture')]")))
    option_categorie.click()

    # Priorité
    priorite_dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Normal']")))
    priorite_dropdown.click()
    option_priorite = wait.until(EC.element_to_be_clickable((By.XPATH, "//li[contains(text(),'Urgent')]")))
    option_priorite.click()

    # Canal
    canal_dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Client']")))
    canal_dropdown.click()
    option_canal = wait.until(EC.element_to_be_clickable((By.XPATH, "//li[contains(text(),'Email')]")))
    option_canal.click()

    # Bordereau
    bordereau_dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Sélectionner bordereau']")))
    bordereau_dropdown.click()
    option_bordereau = wait.until(EC.element_to_be_clickable((By.XPATH, "//li[contains(text(),'Bordereau Test')]")))
    option_bordereau.click()

    # Description
    description = driver.find_element(By.XPATH, "//textarea[@formcontrolname='courrierContenu']")
    description.send_keys("Ceci est un test d’ajout de courrier automatisé avec Selenium.")

    # Upload fichier
    upload_button = driver.find_element(By.XPATH, "//button[contains(text(),'Choisir')]")
    upload_button.click()
    time.sleep(1)

    upload_input = driver.find_element(By.XPATH, "//input[@type='file']")
    fichier_test = os.path.abspath("image_tester")

    #Enregistrement
    enregistrer_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Enregistrer')]")))
    enregistrer_button.click()

    time.sleep(5)
    print("✅ Courrier ajouté avec succès")
