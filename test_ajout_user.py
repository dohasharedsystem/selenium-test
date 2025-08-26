import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.maximize_window()


driver = webdriver.Chrome()
driver.get("http://emailroom.sharedsystem.com/login")


driver.find_element(By.CSS_SELECTOR, "[formcontrolname='identifier']").send_keys("yassine")
driver.find_element(By.CSS_SELECTOR, "input[placeholder='Mot de passe']").send_keys("yassine1")
driver.find_element(By.XPATH, "//button[contains(text(), 'Se connecter')]").click()


WebDriverWait(driver, 10).until(EC.url_contains("emailroom.sharedsystem.com"))
driver.get("http://emailroom.sharedsystem.com/pages/gestion-des-users")


ajouter_btn = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Ajouter')]"))
)
ajouter_btn.click()


wait = WebDriverWait(driver, 10)


wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[formcontrolname='TUserLastName']"))).send_keys("TestNom")

driver.find_element(By.CSS_SELECTOR, "[formcontrolname='TUserFirstName']").send_keys("TestPrenom")

driver.find_element(By.CSS_SELECTOR, "[formcontrolname='TUserPhoneNumber']").send_keys("0612345678")

driver.find_element(By.CSS_SELECTOR, "[formcontrolname='TUserFunction']").send_keys("Développeuse QA")

driver.find_element(By.CSS_SELECTOR, "[formcontrolname='TUserLogin']").send_keys("testuser")

driver.find_element(By.CSS_SELECTOR, "[formcontrolname='TUserEmail']").send_keys("testuser@example.com")

driver.find_elements(By.CSS_SELECTOR, "input[type='password']")[0].send_keys("Test1234*")

driver.find_elements(By.CSS_SELECTOR, "input[type='password']")[1].send_keys("Test1234*")


enregistrer_btn = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Enregistrer')]"))
)
enregistrer_btn.click()


time.sleep(3)


driver.quit()
