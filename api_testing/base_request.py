import pprint
import requests


class BaseRequest:
    """Общий класс для отправки запросов к Petstore API."""

    def __init__(self, base_url, timeout=10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})

    def _request(self, method, endpoint, endpoint_id=None, body=None,
                 expected_status=None):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        if endpoint_id is not None:
            url = f"{url}/{endpoint_id}"

        response = self.session.request(
            method=method,
            url=url,
            json=body,
            timeout=self.timeout
        )

        # Логирование ответа — по мотивам примера преподавателя.
        pprint.pprint(f"{method} example")
        pprint.pprint(response.url)
        pprint.pprint(response.status_code)
        pprint.pprint(response.reason)
        pprint.pprint(response.text)
        pprint.pprint("**********")

        if expected_status is not None:
            allowed_statuses = (
                expected_status
                if isinstance(expected_status, tuple)
                else (expected_status,)
            )
            assert response.status_code in allowed_statuses, (
                f"Ожидался статус из {allowed_statuses}, "
                f"получен {response.status_code}: {response.text}"
            )
        else:
            response.raise_for_status()

        return response

    def get(self, endpoint, endpoint_id=None, expected_status=None):
        return self._request(
            "GET", endpoint, endpoint_id=endpoint_id,
            expected_status=expected_status
        )

    def post(self, endpoint, body, endpoint_id=None, expected_status=None):
        return self._request(
            "POST", endpoint, endpoint_id=endpoint_id, body=body,
            expected_status=expected_status
        )

    def put(self, endpoint, endpoint_id, body, expected_status=None):
        return self._request(
            "PUT", endpoint, endpoint_id=endpoint_id, body=body,
            expected_status=expected_status
        )

    def delete(self, endpoint, endpoint_id, expected_status=None):
        return self._request(
            "DELETE", endpoint, endpoint_id=endpoint_id,
            expected_status=expected_status
        )


BASE_URL_PETSTORE = "https://petstore.swagger.io/v2"
base_request = BaseRequest(BASE_URL_PETSTORE)
