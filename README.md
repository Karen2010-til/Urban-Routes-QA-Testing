# URBAN ROUTES – PRUEBAS AUTOMATIZADAS | AUTOMATED TESTING

## 🇲🇽 Español

### Descripción del proyecto

En este proyecto se automatizaron pruebas funcionales de la aplicación web **Urban Routes** utilizando Python y Selenium WebDriver.

El objetivo fue verificar el correcto funcionamiento del proceso de solicitud de un taxi, desde la configuración de la ruta hasta la búsqueda y asignación de un conductor.

### Tecnologías y herramientas

- **Python:** lenguaje utilizado para desarrollar las pruebas automatizadas.
- **Selenium WebDriver:** automatización de las interacciones con la aplicación web.
- **Pytest:** ejecución y validación de las pruebas.
- **Page Object Model (POM):** patrón de diseño utilizado para organizar los localizadores y métodos de interacción con la página.
- **Chrome WebDriver:** navegador utilizado para ejecutar las pruebas.
- **PyCharm:** entorno de desarrollo utilizado para escribir, organizar y ejecutar el código.

### Escenarios de prueba

Se automatizaron nueve escenarios correspondientes al flujo de solicitud de un taxi:

1. Configurar una ruta.
2. Seleccionar la tarifa Comfort.
3. Agregar un número de teléfono.
4. Agregar una tarjeta bancaria.
5. Escribir un mensaje para el conductor.
6. Solicitar una manta y pañuelos.
7. Solicitar dos helados.
8. Verificar la búsqueda de un taxi.
9. Verificar la asignación de un conductor.

### Estructura y funcionamiento del código

El proyecto utiliza el patrón **Page Object Model (POM)** para separar los elementos de la página web de los casos de prueba.

- **UrbanRoutesPage:** contiene los localizadores y métodos para interactuar con los elementos de la aplicación.
- **TestUrbanRoutes:** contiene los casos de prueba automatizados.
- **Métodos `get_`:** permiten localizar u obtener elementos e información de la página.
- **Métodos `set_`:** introducen datos en los campos, como direcciones, teléfono o mensajes.
- **Métodos `click_`:** realizan clics en botones y otros elementos interactivos.
- **Assert:** permite verificar que los resultados obtenidos coincidan con los resultados esperados.

Los métodos de la clase `UrbanRoutesPage` se utilizan desde `TestUrbanRoutes` para ejecutar y validar cada escenario de prueba.

### Cómo ejecutar las pruebas

1. Abrir el proyecto en PyCharm.
2. Activar el entorno virtual del proyecto.
3. Instalar las dependencias necesarias, si aún no están instaladas.
4. Abrir la terminal en el directorio raíz del proyecto.
5. Ejecutar todas las pruebas con:

```bash
pytest
```

Para ejecutar únicamente el archivo de pruebas de Urban Routes:

```bash
pytest tests/test_urban_routes.py
```

### Resultados

Las nueve pruebas automatizadas se ejecutaron correctamente.

**Resultado: 9 passed.**

---

## 🇬🇧 English

### Project Description

This project involved automating functional tests for the **Urban Routes** web application using Python and Selenium WebDriver.

The objective was to verify the taxi ordering process, from route configuration to taxi search and driver assignment.

### Technologies and Tools

- **Python:** programming language used to develop the automated tests.
- **Selenium WebDriver:** used to automate interactions with the web application.
- **Pytest:** test execution and validation framework.
- **Page Object Model (POM):** design pattern used to organize page locators and interaction methods.
- **Chrome WebDriver:** browser used to execute the tests.
- **PyCharm:** development environment used to write, organize, and run the code.

### Test Scenarios

Nine test scenarios were automated to validate the taxi ordering workflow:

1. Set up a route.
2. Select the Comfort fare.
3. Add a phone number.
4. Add a bank card.
5. Enter a message for the driver.
6. Request a blanket and tissues.
7. Request two ice creams.
8. Verify the taxi search process.
9. Verify driver assignment.

### Code Structure and Functionality

The project follows the **Page Object Model (POM)** design pattern to separate web page elements from test cases.

- **UrbanRoutesPage:** contains the locators and methods used to interact with the application.
- **TestUrbanRoutes:** contains the automated test cases.
- **`get_` methods:** locate or retrieve page elements and information.
- **`set_` methods:** enter data into fields, such as addresses, phone numbers, and messages.
- **`click_` methods:** perform clicks on buttons and other interactive elements.
- **Assert statements:** verify that actual results match expected results.

The methods defined in the `UrbanRoutesPage` class are used by `TestUrbanRoutes` to execute and validate each test scenario.

### How to Run the Tests

1. Open the project in PyCharm.
2. Activate the project's virtual environment.
3. Install the required dependencies if they are not already installed.
4. Open the terminal in the project's root directory.
5. Run all tests using:

```bash
pytest
```

To run only the Urban Routes test file:

```bash
pytest tests/test_urban_routes.py
```

### Test Results


# URBAN ROUTES – AUTOMATED TESTING

## Description

This project involved automating functional tests for the Urban Routes application using Selenium and Python.

Different features of the taxi request process were tested, from route configuration to driver assignment.

## Technologies and Tools Used

- **Python:** Programming language used to develop the tests.
- **Selenium WebDriver:** Used to automate interactions with the web application.
- **Pytest:** Used to run and validate automated tests.
- **Page Object Model (POM):** Design pattern used to organize page locators and interaction methods.
- **Chrome WebDriver:** Browser used to execute the tests.
- **PyCharm:** IDE used to write, organize, and run the code.

## Test Scenarios

The following nine scenarios were tested:

1. Configure a route.
2. Select the Comfort fare.
3. Add a phone number.
4. Add a bank card.
5. Enter a message for the driver.
6. Request a blanket and tissues.
7. Request two ice creams.
8. Verify the taxi search process.
9. Verify driver assignment.

## Code Structure and Functionality

The project uses the Page Object Model (POM) design pattern to separate web page elements from test cases.

- **Classes:** `UrbanRoutesPage` contains the page locators and interaction methods, while `TestUrbanRoutes` contains the automated test cases.
- **def:** Defines a function or method that performs a specific task.
- **get:** Methods beginning with `get_` locate or retrieve page elements or information.
- **set:** Methods beginning with `set_` enter data into fields, such as addresses, phone numbers, or messages.
- **click:** Methods beginning with `click_` interact with buttons and other page elements.
- **Assert:** Statements used to verify that the actual result matches the expected result.

The methods in the `UrbanRoutesPage` class are called from `TestUrbanRoutes` to execute and validate each test scenario.

## How to Run the Tests

1. Open the project in PyCharm.
2. Activate the project's virtual environment.
3. Install the required dependencies if they are not already installed.
4. Open the terminal in the project's root directory.
5. Run all tests using the following command:

```bash
pytest
```

To run tests from a specific file:

```bash
pytest tests/test_urban_routes.py
```

## Test Results

All nine automated tests were executed successfully, with a result of **9 passed**.
All nine automated tests were executed successfully.

**Result: 9 passed.**
