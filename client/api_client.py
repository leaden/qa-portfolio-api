"""
ApiClient: capa de abstracción sobre 'requests'.
Centraliza la URL base, headers y manejo de respuestas para que los tests
no dependan directamente de la librería HTTP (facilita mantenimiento
y permite cambiar de librería sin tocar los tests).
"""
import requests


class ApiClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def get(self, path: str, params: dict = None) -> requests.Response:
        return self.session.get(f"{self.base_url}{path}", params=params)

    def post(self, path: str, json: dict = None) -> requests.Response:
        return self.session.post(f"{self.base_url}{path}", json=json)

    def put(self, path: str, json: dict = None) -> requests.Response:
        return self.session.put(f"{self.base_url}{path}", json=json)

    def patch(self, path: str, json: dict = None) -> requests.Response:
        return self.session.patch(f"{self.base_url}{path}", json=json)

    def delete(self, path: str) -> requests.Response:
        return self.session.delete(f"{self.base_url}{path}")
