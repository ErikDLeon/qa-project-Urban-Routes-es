# Proyecto de Automatización de Pruebas: Urban Routes

## Descripción del proyecto
Este trabajo realiza la automatización de pruebas de principio a fin para la plataforma de **Urban Routes**. El objetivo principal es verificar todo el flujo para la reserva de un automóvil en la tarifa Comfort, validando también, desde la entrada de ubicaciones hasta la comprobación de que un conductor fue asignado.

## Tecnologías y técnicas usadas en el proyecto
* **Lenguaje de programación**: Python 3
* **Automatización**: Selenium WebDriver
* **Framework de pruebas**: Pytest
* **Patrón de diseños**: Page Object Model (**POM**)
* **Localización de elementos**: XPath, CSS Selectors, ID y Class Name
* **Manejo de sincronización**: WebDriverWait, expected_conditions y time.sleep

## Cobertura de pruebas
1. `test_set_route`: Para configurar la dirección de inicio y destino del viaje.
2. `test_select_comfort_tariff`: Selección de la tarifa *Comfort*.
3. `test_set_phone_number`: Llenado y confirmación del número de teléfono con código de confirmación SMS.
4. `test_add_a_credit_card`: Vinculación de tarjeta de crédito o débito.
5. `test_add_message_for_driver`: Redacción de un mensaje para el conductor.
6. `test_add_blanket_and_handkerchiefs`: Solicitud de manta y pañuelos usando un switch.
7. `test_add_2_ice_creams`: Selección de 2 helados para el viaje.
8. `test_modal_search_car_text`: Confirmación de la aparición de la ventana emergente de búsqueda.
9. `test_modal_driver_info`: Verificación de la asignación del conductor al viaje.

## Instrucciones para ejecutar las pruebas

### Requisitos previos (precondiciones)

Tener instalado `Python 3.10` o superior 
Tener instalado el Navegador `Google Chrome`

### Instalación de dependencias necesarias
Indispensable tener instalados y/o activo:
* Un entorno virtual (`.venv`)
* `Selenium`: pip install selenium
* `Pytest`: pip install pytest
