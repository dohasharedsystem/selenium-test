from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Configuration
options = Options()
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 15)

# Étape 1 : Connexion
driver.get("http://emailroom.sharedsystem.com/login")

username_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@formcontrolname='identifier']")))
username_input.send_keys("yassine")

password_input = driver.find_element(By.XPATH, "//input[@placeholder='Mot de passe']")
password_input.send_keys("yassine1")

login_button = driver.find_element(By.XPATH, "//button[contains(text(),'Se connecter')]")
login_button.click()

# Étape 2 : Attendre que la page d'accueil soit bien chargée (dashboard)
wait.until(EC.url_contains("/dashboard"))  # ou remplace par un élément spécifique du dashboard

# Étape 3 : Aller manuellement à la page des types de courriers
driver.get("http://emailroom.sharedsystem.com/pages/type_courrier")

# Étape 4 : Cliquer sur le bouton "Ajouter"
ajouter_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button//span[contains(text(),'Ajouter')]")))
ajouter_btn.click()

# Étape 5 : Remplir le champ "name" avec "teste 1"
nom_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@formcontrolname='name']")))
nom_input.clear()
nom_input.send_keys("teste 1")

# Étape 6 : Cliquer sur le bouton "Créer"
creer_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button//span[contains(text(),'Créer')]")))
creer_btn.click()

# Fin
print("✅ Type de courrier 'teste 1' ajouté avec succès.")
driver.quit()
