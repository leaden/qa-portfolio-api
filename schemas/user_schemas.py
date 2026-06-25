"""
Esquemas JSON usados para validar la estructura de las respuestas de la API
con jsonschema. Validar el esquema (y no solo valores puntuales) detecta
cambios inesperados en el contrato de la API, algo que un simple
assert campo == valor no cubre.

Basado en el contrato documentado de DummyJSON (https://dummyjson.com/docs/users).
"""

USER_SCHEMA = {
    "type": "object",
    "required": ["id", "username", "email", "firstName", "lastName", "image"],
    "properties": {
        "id": {"type": "integer"},
        "username": {"type": "string"},
        "email": {"type": "string"},
        "firstName": {"type": "string"},
        "lastName": {"type": "string"},
        "image": {"type": "string"},
    },
}

USER_LIST_RESPONSE_SCHEMA = {
    "type": "object",
    "required": ["users", "total", "skip", "limit"],
    "properties": {
        "users": {"type": "array", "items": USER_SCHEMA},
        "total": {"type": "integer"},
        "skip": {"type": "integer"},
        "limit": {"type": "integer"},
    },
}

LOGIN_RESPONSE_SCHEMA = {
    "type": "object",
    "required": ["id", "username", "email", "accessToken", "refreshToken"],
    "properties": {
        "id": {"type": "integer"},
        "username": {"type": "string"},
        "email": {"type": "string"},
        "accessToken": {"type": "string"},
        "refreshToken": {"type": "string"},
    },
}
