"""
Suite de pruebas para operaciones de escritura: POST, PUT, PATCH, DELETE.
Cubre el ciclo de vida completo de un recurso (CRUD).

Nota: DummyJSON simula las escrituras (no persisten realmente en el servidor),
pero sí valida y devuelve la respuesta como lo haría una API real, por lo que
sirve perfectamente para practicar automatización de pruebas de API.
"""
import pytest


@pytest.mark.smoke
def test_crear_usuario(api_client):
    """Crear un usuario debe devolver 201 y un id generado."""
    payload = {"firstName": "Maribel", "lastName": "Diaz", "age": 28}
    response = api_client.post("/users/add", json=payload)

    assert response.status_code == 201
    body = response.json()
    assert "id" in body
    assert body["firstName"] == payload["firstName"]
    assert body["lastName"] == payload["lastName"]


def test_actualizar_usuario_completo_put(api_client):
    """PUT debe actualizar el recurso y devolver 200 con los datos modificados."""
    payload = {"firstName": "Maribel", "lastName": "Diaz Jimenez"}
    response = api_client.put("/users/2", json=payload)

    assert response.status_code == 200
    assert response.json()["lastName"] == "Diaz Jimenez"


def test_actualizar_usuario_parcial_patch(api_client):
    """PATCH debe permitir actualizar solo un campo sin afectar el resto."""
    payload = {"age": 30}
    response = api_client.patch("/users/2", json=payload)

    assert response.status_code == 200
    assert response.json()["age"] == 30


def test_eliminar_usuario(api_client):
    """DELETE debe devolver 200 y marcar el recurso como eliminado (isDeleted)."""
    response = api_client.delete("/users/2")

    assert response.status_code == 200
    body = response.json()
    assert body["isDeleted"] is True
    assert "deletedOn" in body


@pytest.mark.parametrize("payload,campo_esperado", [
    ({"firstName": "Ana", "lastName": "Torres"}, "firstName"),
    ({"firstName": "Pedro", "lastName": "Lopez"}, "lastName"),
])
def test_crear_usuario_con_distintos_datos(api_client, payload, campo_esperado):
    """Prueba parametrizada: la API debe respetar cualquier dato válido enviado."""
    response = api_client.post("/users/add", json=payload)

    assert response.status_code == 201
    assert response.json()[campo_esperado] == payload[campo_esperado]
