"""
Suite de pruebas para el endpoint de autenticación: /auth/login.
Usa las credenciales de ejemplo publicadas en la documentación oficial
de DummyJSON (usuario "emilys"), válidas para cualquiera que use la API pública.
"""
import pytest
from jsonschema import validate
from schemas.user_schemas import LOGIN_RESPONSE_SCHEMA

VALID_USERNAME = "emilys"
VALID_PASSWORD = "emilyspass"


@pytest.mark.smoke
def test_login_exitoso(api_client):
    """Un login con credenciales válidas debe devolver un access token."""
    payload = {"username": VALID_USERNAME, "password": VALID_PASSWORD}
    response = api_client.post("/auth/login", json=payload)

    assert response.status_code == 200
    validate(instance=response.json(), schema=LOGIN_RESPONSE_SCHEMA)
    assert response.json()["username"] == VALID_USERNAME


def test_login_password_incorrecta(api_client):
    """Una contraseña incorrecta no debe devolver un token de acceso.

    Nota: se valida el comportamiento (sin token, status de error) en vez de
    un código exacto, porque distintas versiones de la API pueden usar 400
    o 401 para credenciales inválidas.
    """
    payload = {"username": VALID_USERNAME, "password": "password_incorrecta"}
    response = api_client.post("/auth/login", json=payload)

    assert response.status_code in (400, 401)
    assert "accessToken" not in response.json()


def test_login_usuario_inexistente(api_client):
    """Un usuario que no existe no debe poder autenticarse."""
    payload = {"username": "usuario_que_no_existe_123", "password": "cualquiera"}
    response = api_client.post("/auth/login", json=payload)

    assert response.status_code in (400, 401, 404)
    assert "accessToken" not in response.json()


def test_login_campos_vacios(api_client):
    """No se debe permitir login sin usuario ni contraseña."""
    response = api_client.post("/auth/login", json={"username": "", "password": ""})

    assert response.status_code in (400, 401)
