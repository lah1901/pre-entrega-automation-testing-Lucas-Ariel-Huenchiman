# Proyecto: pre-entrega-automation-testing-Lucas-Ariel-Huenchiman



# Propósito
Este proyecto tiene como objetivo automatizar pruebas funcionales de la plataforma de comercio electrónico SauceDemo utilizando Selenium WebDriver y Pytest. A través de scripts modulares y reutilizables, se validan aspectos clave del flujo de usuario, como:
• 	Inicio de sesión con credenciales válidas
• 	Visualización y estructura del catálogo de productos
• 	Interacción con elementos de la interfaz (menú, carrito, filtros)
• 	Comportamiento del carrito de compras al agregar productos
El proyecto está diseñado para facilitar la ejecución de pruebas automatizadas en navegadores Chrome, con configuración dinámica del driver y manejo de esperas explícitas e implícitas. Su estructura modular permite escalar fácilmente los casos de prueba y reutilizar funciones auxiliares para mejorar la mantenibilidad del código.



# Tecnologías usadas
Python 3.11.5
Pytest 8.4.2
Selenium Webdriver 4.36.0
Git
GitHub



# Instalación de dependencias
Para ejecutar este proyecto, es necesario instalar algunas librerías externas. Seguí estos pasos:
1. Asegurate de tener Python 3 instalado en tu sistema.
2. Abrí una terminal o consola en la carpeta del proyecto.
3. Ejecutá el siguiente comando para instalar las dependencias necesarias:
```bash
 pip install selenium pytest webdriver-manager pytest-html
 ```
Estas librerías permiten automatizar el navegador, ejecutar pruebas y gestionar el driver de Chrome automáticamente y generar reportes en HTML.

4. (Opcional) Si querés guardar estas dependencias para futuras instalaciones, podés crear un archivo llamado requirements.txt con el siguiente contenido:

selenium
pytest
webdriver-manager
pytest-html

Y luego, para instalar todo desde ese archivo, usá:
```bash
pip install -r requirements.txt
```



# Ejecución de pruebas
Para ejecutar los tests, seguí estos pasos desde la carpeta raíz del proyecto:
1. Abrí una terminal en la carpeta del proyecto.
2. Ejecutá el siguiente comando para correr todos los tests y ver los resultados en detalle:
```bash
pytest -v
```

Esto ejecutará todos los casos definidos en test_saucedemo.py, incluyendo:
• 	Verificación de login exitoso
• 	Validación del catálogo de productos
• 	Prueba del funcionamiento del carrito de compras

Si querés generar un reporte en formato HTML, usá el siguiente comando desde la carpeta raíz del proyecto:
```bash
pytest test/test_saucedemo.py -v --html=reports/reporte.html --self-contained-html 
```

Esto creará, en la carpeta raíz, un archivo llamado reporte.html con los resultados, que podés abrir en cualquier navegador.
