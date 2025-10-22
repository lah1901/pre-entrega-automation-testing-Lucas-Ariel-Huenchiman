import pytest  # Importa el framework de testing Pytest
from selenium.webdriver.common.by import By  # Importa el localizador de elementos HTML (por ejemplo: By.ID, By.CLASS_NAME, etc.)
from selenium.webdriver.support.ui import WebDriverWait  # Importa herramientas para manejar esperas explícitas en Selenium
from selenium.webdriver.support import expected_conditions as EC  # Importa herramientas para manejar esperas explícitas en Selenium
import time  # Importa el módulo time para agregar pausas (sleep) durante la ejecución
import sys  # Importa módulos del sistema para manipular rutas y acceder a carpetas
import os  # Importa módulos del sistema para manipular rutas y acceder a carpetas
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))  # Agrega el directorio padre al path para poder importar módulos desde utils
from utils.helpers import login_saucedemo, get_driver  # Importa funciones auxiliares para iniciar el navegador y realizar login



# Fixture que configura el navegador antes de cada test y lo cierra al final
@pytest.fixture
def driver():
    # Inicializa el navegador con configuración personalizada (incluye espera implícita)
    driver = get_driver()   
    
    # Devuelve el driver al test para que pueda usarse
    yield driver  

    # Cierra el navegador al finalizar el test
    driver.quit()



# Test que verifica el login exitoso y la carga de la página de productos
def test_login(driver):
    # Realiza el login con credenciales válidas
    login_saucedemo(driver)

     # Espera explícita para confirmar redirección y carga de título de la página
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'div.header_secondary_container .title'))
    )

    # Verifica que la URL sea la esperada después del login
    assert "/inventory.html" in driver.current_url

    # Verifica que el título de la página sea "Products"
    page_title  = driver.find_element(By.CSS_SELECTOR, 'div.header_secondary_container .title').text
    assert page_title == 'Products'

    time.sleep(5)  # Pausa para visualizar el resultado



# Test que valida la estructura y elementos visibles del catálogo de productos
def test_catalog( driver ):
    # Realiza el login
    login_saucedemo( driver )

    # Espera explícita para asegurar que los productos estén cargados
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, 'inventory_item'))
    )

    # Verifica el título de la página
    assert driver.title == "Swag Labs"

    # Verifica que haya al menos un producto en el catálogo
    products_cards = driver.find_elements(By.CLASS_NAME, 'inventory_item')
    assert len(products_cards) > 0

    # Espera explícita para el menú hamburguesa
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, 'react-burger-menu-btn'))
    )

    # Verifica que el menú hamburguesa esté presente
    menu_button = driver.find_element(By.ID, 'react-burger-menu-btn')
    assert menu_button.is_displayed()

    # Espera explícita para el ícono del carrito
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, 'shopping_cart_link'))
    )

    # Verifica que el ícono del carrito esté presente
    cart_icon = driver.find_element(By.CLASS_NAME, 'shopping_cart_link')
    assert cart_icon.is_displayed()

    # Espera explícita para el filtro de productos
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, 'product_sort_container'))
    )

    # Verifica que el filtro de productos esté presente
    filter_dropdown = driver.find_element(By.CLASS_NAME, 'product_sort_container')
    assert filter_dropdown.is_displayed()

    # Verifica que cada tarjeta de producto tenga nombre, precio y botón
    for product in products_cards:
        name = product.find_element(By.CLASS_NAME, 'inventory_item_name')
        price = product.find_element(By.CLASS_NAME, 'inventory_item_price')
        button = product.find_element(By.TAG_NAME, 'button')

        assert name.is_displayed()
        assert price.is_displayed()
        assert button.is_displayed()
    
    time.sleep(5)  # Pausa para visualizar el resultado




# Test que verifica el funcionamiento del carrito de compras
def test_cart(driver):
    # Realiza el login
    login_saucedemo(driver)

    # Espera explícita para asegurar que los productos estén cargados
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, 'inventory_item'))
    )

    # Obtiene los productos disponibles en el catálogo
    product_cards = driver.find_elements(By.CLASS_NAME, 'inventory_item')
    assert len(product_cards) >= 1  # Verifica que haya al menos 1 producto

    # Intenta obtener el contador actual del carrito (si existe)
    try:
        initial_count = int(driver.find_element(By.CLASS_NAME, 'shopping_cart_badge').text)
    except:
        initial_count = 0   # Si no existe, se asume que está vacío

    # Añade un solo producto al carrito
    product_cards[0].find_element(By.TAG_NAME, 'button').click()

     # Espera a que aparezca el contador del carrito
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, 'shopping_cart_badge'))
    )

    # Verifica que el contador se incrementó en uno
    count_after_first = int(driver.find_element(By.CLASS_NAME, 'shopping_cart_badge').text)
    assert count_after_first == initial_count + 1

    # Añade más productos si hay al menos 2
    additional_products = [1] if len(product_cards) >= 2 else []

    for i in additional_products:
        product_cards[i].find_element(By.TAG_NAME, 'button').click()

    # Espera a que se actualice el contador del carrito
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, 'shopping_cart_badge'))
    )

    # Verifica el nuevo valor del contador final
    final_count = int(driver.find_element(By.CLASS_NAME, 'shopping_cart_badge').text)
    assert final_count == count_after_first + len(additional_products)

     # Accede a la página del carrito
    driver.find_element(By.CLASS_NAME, 'shopping_cart_link').click()

    # Espera a que la URL cambie a la del carrito
    WebDriverWait(driver, 10).until(
        EC.url_contains("cart.html")
    )

    # Verifica que estamos en la página del carrito
    assert "cart.html" in driver.current_url

    # Espera a que se carguen los productos en el carrito
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, 'cart_item'))
    )

    # Verifica que los productos añadidos están en el carrito
    cart_items = driver.find_elements(By.CLASS_NAME, 'cart_item')
    assert len(cart_items) == final_count

    
    time.sleep(5)  # Pausa para visualizar el resultado





    