from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# URL y credenciales de acceso
URL = 'https://www.saucedemo.com/'
USERNAME = 'standard_user'
PASSWORD = 'secret_sauce'



# Función que configura e inicia el navegador Chrome con WebDriver.
def get_driver(): 
    # Configura el navegador para que se abra en modo pantalla completa (maximizado).
    options  = Options()
    options.add_argument('--start-maximized')


    # Instalación automática del driver de Chrome
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    # Espera implícita global: espera hasta 5 segundos por cada elemento.
    driver.implicitly_wait(5)
    
    return driver





# Función que realiza el login en la página de SauceDemo con credenciales válidas.
def login_saucedemo( driver ): 
    # Abrir la página de login
    driver.get(URL)
    
    # Ingresar credenciales
    driver.find_element(By.NAME,'user-name').send_keys(USERNAME)
    driver.find_element(By.NAME,'password').send_keys(PASSWORD)
    # Hacer clic en el botón de login
    driver.find_element(By.ID,'login-button').click()

    # Espera explícita: esperar a que cargue la lista de productos
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, 'inventory_list'))
    )

    return driver



# Este bloque se ejecuta solo cuando este archivo se corre directamente como script.
# Sirve para iniciar el navegador, hacer login y mostrar la página de productos.
if __name__ == "__main__":
    # Iniciar el navegador
    driver = get_driver()

    # Realizar el login
    login_saucedemo(driver)

    # Esperar 5 segundos para ver la página de productos
    time.sleep(5)

    # Cerrar el navegador después de la pausa
    driver.quit()







