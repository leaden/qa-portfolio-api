"""
Suite de pruebas para los endpoints GET /users de DummyJSON.
Cubre: status codes, validación de esquema, paginación y casos de error.
"""
import pytest
from jsonschema import validate
from schemas.user_schemas import USER_LIST_RESPONSE_SCHEMA, USER_SCHEMA


@pytest.mark.smoke
def test_listar_usuarios_status_code(api_client):
    """El endpoint de listado debe responder 200 OK."""
    response = api_client.get("/users")

    assert response.status_code == 200


def test_listar_usuarios_cumple_esquema(api_client):
    """La respuesta debe cumplir con el contrato de la API (estructura esperada)."""
    response = api_client.get("/users")

    validate(instance=response.json(), schema=USER_LIST_RESPONSE_SCHEMA)


def test_listar_usuarios_respeta_limit(api_client):
    """El parámetro 'limit' debe controlar cuántos usuarios se devuelven."""
    response = api_client.get("/users", params={"limit": 5})
    body = response.json()

    assert body["limit"] == 5
    assert len(body["users"]) == 5


def test_listar_usuarios_respeta_skip(api_client):
    """El parámetro 'skip' debe omitir los primeros N resultados."""
    sin_skip = api_client.get("/users", params={"limit": 1}).json()["users"][0]
    con_skip = api_client.get("/users", params={"limit": 1, "skip": 1}).json()["users"][0]

    assert sin_skip["id"] != con_skip["id"]


@pytest.mark.smoke
def test_obtener_usuario_individual(api_client):
    """Un usuario existente debe devolver sus datos completos."""
    response = api_client.get("/users/1")

    assert response.status_code == 200
    validate(instance=response.json(), schema=USER_SCHEMA)
    assert response.json()["id"] == 1


def test_obtener_usuario_inexistente(api_client):
    """Un usuario que no existe debe devolver 404."""
    response = api_client.get("/users/9999")

    assert response.status_code == 404


@pytest.mark.parametrize("user_id", [1, 2, 3, 5, 7])
def test_usuarios_existentes_tienen_email_valido(api_client, user_id):
    """Prueba parametrizada: varios usuarios deben tener formato de email válido."""
    response = api_client.get(f"/users/{user_id}")
    email = response.json()["email"]

    assert "@" in email and "." in email.split("@")[1]


def test_busqueda_de_usuarios(api_client):
    """El endpoint de búsqueda debe devolver solo usuarios que coincidan con el query."""
    response = api_client.get("/users/search", params={"q": "Emily"})
    body = response.json()

    assert response.status_code == 200
    assert body["total"] >= 1
    assert all("emily" in u["firstName"].lower() for u in body["users"])
