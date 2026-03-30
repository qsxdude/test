import requests
import allure


class BaseRequest:
    def __init__(self):
        self.base_url = "https://petstore.swagger.io/v2"

    def request(self, method, endpoint, json=None):
        url = self.base_url + endpoint

        with allure.step(f"{method.upper()} {url}"):
            response = requests.request(method, url, json=json)

            allure.attach(
                str(json),
                name="request",
                attachment_type=allure.attachment_type.TEXT
            )
            allure.attach(
                response.text,
                name="response",
                attachment_type=allure.attachment_type.TEXT
            )

            return response