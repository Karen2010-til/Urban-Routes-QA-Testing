from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.keys import Keys


class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    request_taxi_button = (By.CSS_SELECTOR, '.button.round')
    final_request_taxi_button = (
        By.XPATH,
        '//button[contains(@class, "smart-button") and .//span[@class="smart-button-main" and text()="Pedir un taxi"]]'
    )
    comfort_icon = (By.XPATH, '//div[@class="tcard-title" and text()="Comfort"]')
    comfort_icon_assert = (By.CSS_SELECTOR, '.tcard.active .tcard-title')
    phone_number_button = (By.XPATH,
                           '//div[@class="np-button" and .//div[@class="np-text" and text()="Número de teléfono"]]')
    phone_number_input = (By.ID, 'phone')
    next_button = (By.CSS_SELECTOR, '.button.full')
    enter_the_code_input = (By.ID, 'code')
    confirm_button = (
        By.XPATH,
        '//form[.//label[@for="code"]]//button[@type="submit" and contains(@class, "full")]'
    )
    card_number_input = (By.ID, 'number')
    card_number_input = (By.ID, 'number')
    card_code_input = (By.CSS_SELECTOR, '.card-code-input input#code')
    add_card_button = (By.CSS_SELECTOR, '.pp-buttons button[type="submit"]')
    payment_method = (By.CSS_SELECTOR, '.pp-button.filled')
    add_card = (By.CSS_SELECTOR, '.pp-plus')
    add_card_submit = (By.CSS_SELECTOR, '.pp-buttons button[type="submit"]')
    payment_method_window = (
        By.XPATH,
        '//div[@class,="payment-picker open"]//div[@class="section active" and .//div[@class="head" and normalize-space()="Método de pago"]]'
    )
    payment_method_close = (
        By.CSS_SELECTOR,
        ".payment-picker.open .section.active > button.close-button.section-close"
    )
    comment_input = (By.ID, 'comment')
    blanket_and_tissues = (
        By.XPATH,
        '//div[@class="r-sw-container"'
        ' and .//div[@class="r-sw-label" and normalize-space()="Manta y pañuelos"]]'
        '//input[@type="checkbox"]'
    )
    ice_cream_counter = (
        By.XPATH,
        '//div[@class="r-group-items"]'
        '[.//div[@class="r-counter-label" and text()="Helado"]]'
        '//div[@class="counter-value"]'
    )
    driver_info = (By.CSS_SELECTOR, '.order-header-content')
    taxi_search_modal = (By.CSS_SELECTOR, "div.order.shown")
    taxi_search_title = (
        By.CSS_SELECTOR,
        ".order.show .order-header-title"
    )
    driver_assigned_title = (
        By.XPATH,
        '//div[contains(@class, "order-header-title") '
        'and contains(., "El conductor llegará en")]'
    )

    # Paso 1. Localizar el elemento
    # Buscar el elemento en la pantalla
    # Abrimos Chrome Dev Tools y localizamos la etiqueta y los atributos
    # Definimos un nombre para la variable
    # Definir la variable con su selector y localizador
    # request_taxi_button = (By.CSS_SELECTOR, '.button.round')

    # Paso 2. Obtener el elemento GETTER
    # Copio el nombre de la variable y creo metodo que se llame get_nombre_de_la_variable
    # def get_request_taxi_button(self):
    #    return self.wait.until(
    #        EC.element_to_be_clickable(self.request_taxi_button)
    #    )

    # Paso 3. Realizar la acción con el elemento
    # SETTER -> Escribir send_keys()
    # CLICKER -> Dar Click click()
    # READER -> Obtiene información del elemento para poder hacer un Assert
    # get_property('value'), get_property('checked') o el metodo .text

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def set_from(self, from_address):
        self.wait.until(
            EC.visibility_of_element_located(self.from_field)
        ).send_keys(from_address)

    def set_to(self, to_address):
        self.wait.until(
            EC.visibility_of_element_located(self.to_field)
        ).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, adress_from, adress_to):
        self.set_from(adress_from)
        self.set_to(adress_to)

    def get_request_taxi_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.request_taxi_button)
        )

    def get_phone_number_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.phone_number_button)
        )

    def click_phone_number_button(self):
        self.get_phone_number_button().click()

    def get_confirm_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.confirm_button)
        )

    def click_confirm_button(self):
        self.get_confirm_button().click()

    def get_phone_number_input(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.phone_number_input)
        )

    def get_next_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.next_button)
        )

    def click_next_button(self):
        self.get_next_button().click()

    def set_phone_number(self, phone_number):
        self.get_phone_number_input().send_keys(phone_number)

    def get_enter_the_code_input(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.enter_the_code_input)
        )

    def set_enter_the_code_input(self, code):
        self.get_enter_the_code_input().send_keys(code)

    def get_card_number_input(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.card_number_input)
        )


    def set_card_number_input(self, card_number):
        self.get_card_number_input().send_keys(card_number)


    def set_card_code_input(self, code):
        self.get_card_code_input().send_keys(code)


    def get_add_card_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_card_button)
        )


    def click_add_card_button(self):
        self.get_add_card_button().click()


    def get_payment_method_window(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.payment_method_window)
        )

    def click_payment_method_close(self):
        self.wait.until(
            EC.element_to_be_clickable(self.payment_method_close)
        ).click()

    def click_request_taxi_button(self):
        self.get_request_taxi_button().click()

    def click_final_request_taxi_button(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.final_request_taxi_button)
        )
        self.driver.execute_script(
            "arguments[0].click();", button
        )

    def get_comfort_icon(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.comfort_icon)
        )


    def click_comfort_icon(self):
        self.get_comfort_icon().click()


    def get_comfort_icon_assert(self):
        return self.wait.until(
            EC.presence_of_element_located(self.comfort_icon_assert)
        )


    def reader_comfort_icon_assert(self):
        return self.get_comfort_icon_assert().text


    def get_payment_method(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.payment_method)
        )

    def click_payment_method(self):
        self.wait.until(
            EC.invisibility_of_element_located(self.enter_the_code_input)
        )
        payment_method = self.get_payment_method()
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            payment_method
        )
        payment_method.click()


    def get_add_card(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_card)
        )


    def click_add_card(self):
        self.get_add_card().click()


    def get_card_number_input(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.card_number_input)
        )


    def set_card_number(self, card_number):
        self.get_card_number_input().send_keys(card_number)


    def get_card_code_input(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.card_code_input)
        )


    def set_card_code(self, card_code):
        self.get_card_code_input().send_keys(card_code)
        self.get_card_code_input().send_keys(Keys.TAB)


    def get_add_card_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_card_submit)
        )


    def click_add_card_button(self):
        self.get_add_card_button().click()

    def get_comment_input(self):
        comment_input = self.wait.until(
            EC.visibility_of_element_located(self.comment_input)
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            comment_input
        )
        return comment_input

    def set_comment(self, comment):
        self.get_comment_input().send_keys(comment)

    def get_blanket_and_tissues(self):
        return self.driver.find_element(*self.blanket_and_tissues)

    def click_blanket_and_tissues(self):
        self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH,
                 '//div[@class="r-sw-container"'
                 ' and .//div[@class="r-sw-label"'
                 ' and normalize-space()="Manta y pañuelos"]]'
                 '//span[contains(@class, "slider")]')
            )
        ).click()

    def is_blanket_and_tissues_selected(self):
        return self.get_blanket_and_tissues().is_selected()

    def get_ice_cream_counter(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ice_cream_counter)
        )

    def click_ice_cream_counter(self):
        ice_cream_plus = (
            By.XPATH,
            '//div[@class="r-group-items"]'
            '[.//div[@class="r-counter-label" and text()="Helado"]]'
            '//div[contains(@class, "counter-plus")]'
        )
        self.wait.until(
            EC.element_to_be_clickable(ice_cream_plus)
        ).click()

    def get_driver_info(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.driver_info)
        )

    def get_taxi_search_modal(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.taxi_search_modal)
        )

    def get_taxi_search_title(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, ".order-header-title")
            )
        )

    def get_driver_assigned_title(self):
        return WebDriverWait(self.driver, 60).until(
            EC.visibility_of_element_located(
                self.driver_assigned_title
            )
        )