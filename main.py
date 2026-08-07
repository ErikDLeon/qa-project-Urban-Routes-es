import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import time

# no modificar (Nota: Tuve que modificar esta parte del código, no se podía correr porque la versión de Selenium había cambiado, pero al final pude hacer el equivalente en esta versión)
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    request_a_taxi_button = (By.CSS_SELECTOR, 'button.round')
    comfort_button = (By.XPATH, '//div[contains(@class, "tcard") and .//div[text()="Comfort"]]')
    phone_number_button = (By.CLASS_NAME, 'np-text')
    popup_phone_number_field = (By.ID, 'phone')
    next_button = (By.CSS_SELECTOR, 'button.full')
    code_field = (By.ID, 'code')
    confirm_code_button = (By.XPATH, '//button[text()="Confirmar"]')
    payment_method_button = (By. CLASS_NAME, 'pp-text')
    add_credit_card_button = (By.XPATH, '//div[text()="Agregar tarjeta"]')
    card_number_field = (By.ID, 'number')
    card_code_number_field = (By.CSS_SELECTOR, '.card-code-input input')
    submit_button = (By.XPATH, '//button[text()="Agregar"]')
    close_popup_button = (By.CSS_SELECTOR, '.payment-picker .close-button')
    payment_method_value = (By.CLASS_NAME, 'pp-value-text')
    message_for_driver_field = (By.ID, 'comment')
    blanket_and_handkerchiefs_switch = (By.XPATH, '//div[div[text()="Manta y pañuelos"]]//span[contains(@class, "slider")]')
    blanket_and_handkerchiefs_checkbox = (By.XPATH, '//div[contains(@class, "r-sw-container") and .//div[text()="Manta y pañuelos"]]//input[@type="checkbox"]')
    add_ice_cream_button = (By.XPATH, '//div[div[text()="Helado"]]//div[contains(@class, "counter-plus")]')
    ice_cream_counter = (By.XPATH, '//div[div[text()="Helado"]]//div[contains(@class, "counter-value")]')
    finish_button = (By.CLASS_NAME, 'smart-button-wrapper')
    modal_title = (By.CLASS_NAME, 'order-header-title')

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def click_request_a_taxi_button(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.request_a_taxi_button)).click()

    def click_comfort_button(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.comfort_button)).click()

    def click_phone_number_button(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.phone_number_button)).click()

    def set_route(self, address_from, address_to):
        self.set_from(address_from)
        self.set_to(address_to)

    def get_comfort_button_class(self):
        return self.driver.find_element(*self.comfort_button).get_attribute("class")

    def set_popup_phone_number_field(self, phone_number):
        self.driver.find_element(*self.popup_phone_number_field).send_keys(phone_number)

    def click_next_button(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.next_button)).click()

    def set_phone_code(self, phone_code):
        self.driver.find_element(*self.code_field).send_keys(phone_code)

    def click_confirm_code_button(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.confirm_code_button)).click()

    def get_phone_number_button_text(self):
        return self.driver.find_element(*self.phone_number_button).text

    def click_payment_method_button(self):
        element = WebDriverWait(self.driver, 5). until(expected_conditions.element_to_be_clickable(self.payment_method_button))
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        element.click()

    def click_add_credit_card_button(self):
        element = WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.add_credit_card_button))
        element.click()

    def set_credit_card_number(self, credit_card_number):
        card_input = WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.card_number_field))
        card_input.send_keys(credit_card_number)

    def set_card_code_number(self, card_code):
        element = WebDriverWait(self.driver, 5).until(expected_conditions.visibility_of_element_located(self.card_code_number_field))
        element.click()
        element.send_keys(card_code)
        element.send_keys(Keys.TAB) #TAB para perder el enfoque

    def click_submit_button(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.submit_button)).click()

    def get_payment_method_text(self):
        return self.driver.find_element(*self.payment_method_value).text

    def click_close_popup_button(self):
        time.sleep(1)
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.close_popup_button)).click()

    def set_message_for_driver(self, message):
        element = WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.message_for_driver_field))
        element.send_keys(message)
        element.send_keys(Keys.TAB) #TAB para perder el enfoque

    def get_message_for_driver_field(self):
        return self.driver.find_element(*self.message_for_driver_field).get_property('value')

    def click_blanket_and_handkerchiefs_switch(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.blanket_and_handkerchiefs_switch)).click()

    def is_blanket_and_handkerchiefs_selected(self):
        return self.driver.find_element(*self.blanket_and_handkerchiefs_checkbox).is_selected()

    def click_add_ice_cream_button(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.add_ice_cream_button)).click()

    def get_ice_cream_number(self):
        return self.driver.find_element(*self.ice_cream_counter).text

    def click_finish_button(self):
        WebDriverWait(self.driver, 5).until(expected_conditions.element_to_be_clickable(self.finish_button)).click()

    def get_modal_title_text(self):
        element = WebDriverWait(self.driver, 15).until(expected_conditions.visibility_of_element_located(self.modal_title))
        return element.text

    def wait_for_driver_info(self):
        return WebDriverWait(self.driver, 60).until(expected_conditions.text_to_be_present_in_element(self.modal_title, "llegará"))


class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        # no lo modifiques, ya que necesitamos un registro adicional habilitado para recuperar el código de confirmación del teléfono
        from selenium.webdriver.chrome.options import Options
        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})
        cls.driver = webdriver.Chrome(options=options)

#1. Configurar la dirección
    def test_set_route(self):
        self.driver.get(data.urban_routes_url) #Abre el link
        time.sleep(2) #Tiempo para que cargue bien la página
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

#2. Seleccionar la tarifa Comfort
    def test_select_comfort_tariff(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_request_a_taxi_button() #Clic en botón de pedir un taxi
        routes_page.click_comfort_button()  #Clic en la tarifa comfort
        assert 'active' in routes_page.get_comfort_button_class()

#3. Rellenar el número de teléfono
    def test_set_phone_number(self):
        routes_page = UrbanRoutesPage(self.driver)
        phone_number = data.phone_number
        routes_page.click_phone_number_button() #Click en botón de número de teléfono
        routes_page.set_popup_phone_number_field(phone_number) #Click en campo de número de teléfono de ventana emergente
        routes_page.click_next_button() #Click en el botón "siguiente" de la ventana emergente
        phone_code = retrieve_phone_code(self.driver) #Conseguir el código que envía la app
        routes_page.set_phone_code(phone_code) #Colocar el código en el campo de código
        routes_page.click_confirm_code_button() #Dar click en confirmar el código
        time.sleep(3) #Tiempo para que se cierre el pop-up
        assert routes_page.get_phone_number_button_text() == data.phone_number

#4. Agregar una tarjeta de crédito.
    def test_add_a_credit_card(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_payment_method_button()
        routes_page.click_add_credit_card_button()
        routes_page.set_credit_card_number(data.card_number)
        routes_page.set_card_code_number(data.card_code)
        routes_page.click_submit_button()
        routes_page.click_close_popup_button()
        assert routes_page.get_payment_method_text() == "Tarjeta"

#5. Escribir un mensaje para el conductor
    def test_add_message_for_driver(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_message_for_driver(data.message_for_driver)
        assert routes_page.get_message_for_driver_field() == data.message_for_driver

#6. Pedir una manta y pañuelos
    def test_add_blanket_and_handkerchiefs(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_blanket_and_handkerchiefs_switch()
        assert routes_page.is_blanket_and_handkerchiefs_selected() == True

#7. Pedir 2 helados
    def test_add_2_ice_creams(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_add_ice_cream_button()
        time.sleep(2)
        routes_page.click_add_ice_cream_button()
        assert routes_page.get_ice_cream_number() == '2'

#8. Aparece el modal para buscar un automóvil
    def test_modal_search_car_text(self):
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.click_finish_button()
        assert routes_page.get_modal_title_text() == "Buscar automóvil"

#9. Esperar a que aparezca la info del conductor en el modal (opcional)
    def test_modal_driver_info(self):
        routes_page = UrbanRoutesPage(self.driver)
        assert routes_page.wait_for_driver_info() ==True

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
