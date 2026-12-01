from data import data
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from pages.urban_routes_page import UrbanRoutesPage
from utils.retrieve_code import retrieve_phone_code

class TestUrbanRoutes:

    def setup_method(self):
        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance':'ALL'})
        self.driver = webdriver.Chrome(service=Service(), options=options)
        self.driver.get(data.urban_routes_url)
        self.routes_page = UrbanRoutesPage(self.driver)


    def test_1_set_route(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        assert self.routes_page.get_from() == address_from
        assert self.routes_page.get_to() == address_to

    def test_2_select_comfort_tariff(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()

        assert self.routes_page.reader_comfort_icon_assert() == "Comfort"

    def test_3_add_phone_number(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_phone_number_button()
        self.routes_page.set_phone_number(data.phone_number)
        self.routes_page.click_next_button()
        code = retrieve_phone_code(self.driver)
        self.routes_page.set_enter_the_code_input(code)
        self.routes_page.click_confirm_button()

    def test_4_add_credit_card(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_payment_method()
        self.routes_page.click_add_card()
        self.routes_page.set_card_number(data.card_number)
        self.routes_page.set_card_code(data.card_code)
        self.routes_page.click_add_card_button()
        assert self.driver.find_element(
            By.XPATH,
            '//div[@class="payment-picker open"]//div[@class="head" and normalize-space()="Método de pago"]'
        ).is_displayed()
        self.routes_page.click_payment_method_close()

    def test_5_write_message(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.set_comment(data.message_for_driver)
        print("Mensaje escrito:", self.routes_page.get_comment_input().get_attribute("value"))

    def test_6_request_blanket_and_tissues(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_blanket_and_tissues()

        assert self.routes_page.is_blanket_and_tissues_selected()

    def test_7_order_two_ice_creams(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_ice_cream_counter()
        self.routes_page.click_ice_cream_counter()

        assert self.routes_page.get_ice_cream_counter().text == "2"

    def test_8_look_for_a_taxi(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_phone_number_button()
        self.routes_page.set_phone_number(data.phone_number)
        self.routes_page.click_next_button()
        code = retrieve_phone_code(self.driver)
        self.routes_page.set_enter_the_code_input(code)
        self.routes_page.click_confirm_button()
        self.routes_page.click_payment_method()
        self.routes_page.click_add_card()
        self.routes_page.set_card_number(data.card_number)
        self.routes_page.set_card_code(data.card_code)
        self.routes_page.click_add_card_button()
        self.routes_page.click_payment_method_close()
        self.routes_page.set_comment(data.message_for_driver)
        self.routes_page.click_blanket_and_tissues()
        self.routes_page.click_ice_cream_counter()
        self.routes_page.click_ice_cream_counter()
        self.routes_page.click_final_request_taxi_button()

        assert self.routes_page.get_taxi_search_title().text.startswith("Buscar automóvil")

    def test_9_driver_assigned(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_phone_number_button()
        self.routes_page.set_phone_number(data.phone_number)
        self.routes_page.click_next_button()
        code = retrieve_phone_code(self.driver)
        self.routes_page.set_enter_the_code_input(code)
        self.routes_page.click_confirm_button()
        self.routes_page.click_payment_method()
        self.routes_page.click_add_card()
        self.routes_page.set_card_number(data.card_number)
        self.routes_page.set_card_code(data.card_code)
        self.routes_page.click_add_card_button()
        self.routes_page.click_payment_method_close()
        self.routes_page.set_comment(data.message_for_driver)
        self.routes_page.click_blanket_and_tissues()
        self.routes_page.click_ice_cream_counter()
        self.routes_page.click_ice_cream_counter()
        self.routes_page.click_final_request_taxi_button()

        driver_title = self.routes_page.get_driver_assigned_title()
        assert "El conductor llegará en" in driver_title.text


    def teardown_method(self):
        self.driver.quit()
