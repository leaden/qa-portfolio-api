# 🔌 API Test Automation Suite — DummyJSON

![Tests](https://github.com/leaden/qa-portfolio-api/actions/workflows/tests.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Pytest](https://img.shields.io/badge/Pytest-8.3-green)

Suite de pruebas automatizadas de API REST contra [DummyJSON](https://dummyjson.com), construida con **Pytest + Requests**, con **validación de esquemas JSON** e integrada con **CI/CD (GitHub Actions)**.

Este proyecto forma parte de mi portafolio de QA Automation y demuestra cómo diseñar pruebas de API mantenibles, con separación de responsabilidades y validación de contrato.

## 🎯 Qué cubre esta suite

- ✅ **GET**: listado de usuarios, paginación, usuario individual, casos 404, validación de esquema con `jsonschema`.
- ✅ **POST / PUT / PATCH / DELETE**: ciclo de vida completo de un recurso (CRUD).
- ✅ **Autenticación**: login con casos exitosos y casos de error (credenciales inválidas, usuario inexistente, campos vacíos).
- ✅ **Validación de contrato**: además de validar valores puntuales, se valida que la estructura completa de la respuesta cumpla el esquema esperado — esto detecta cambios inesperados en la API que un simple `assert` no vería.
- ✅ **CI/CD**: los tests corren automáticamente en cada push/PR y una vez al día, para detectar si la API externa cambió su comportamiento.

## 🛠️ Stack técnico

| Herramienta | Uso |
|---|---|
| Requests | Cliente HTTP |
| Pytest | Framework de testing y fixtures |
| jsonschema | Validación de contrato/esquema de respuestas |
| pytest-html | Reportes HTML de ejecución |
| GitHub Actions | Integración continua (CI) |

## 📂 Estructura del proyecto

```
qa-portfolio-api/
├── client/
│   └── api_client.py      # Wrapper sobre requests (capa de abstracción HTTP)
├── schemas/
│   └── user_schemas.py    # Esquemas JSON para validar contratos de la API
├── tests/
│   ├── test_get_users.py
│   ├── test_users_crud.py
│   └── test_auth.py
├── conftest.py             # Fixtures compartidos (cliente de API)
├── pytest.ini
├── requirements.txt
└── .github/workflows/
    └── tests.yml
```

## 🚀 Cómo correrlo localmente

```bash
# 1. Clonar el repositorio
git clone https://github.com/leaden/qa-portfolio-api.git
cd qa-portfolio-api

# 2. Crear entorno virtual
python3.11 -m venv venv
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar todos los tests
pytest

# 5. Ejecutar solo los smoke tests
pytest -m smoke

# 6. Ver el reporte generado
open reports/report.html
```

## 🧠 Decisiones de diseño

- **Capa de cliente (`ApiClient`)**: aísla los tests de la librería HTTP concreta. Si en el futuro se cambia `requests` por otra librería, solo se modifica un archivo.
- **Validación de esquema (`jsonschema`)**: en vez de revisar campo por campo, se valida el contrato completo de la respuesta — más robusto ante cambios silenciosos en la API.
- **Tests organizados por dominio**: separar lectura (GET), escritura (CRUD) y autenticación facilita encontrar y mantener casos de prueba.
- **Markers (`@pytest.mark.smoke`)**: permiten correr un subconjunto crítico antes de la suite completa, como en un pipeline real.

## 📌 Próximas mejoras

- [ ] Agregar pruebas de rendimiento básicas (tiempo de respuesta)
- [ ] Integrar reportes Allure
- [ ] Agregar pruebas de contrato con Pact
- [ ] Ejecución en paralelo con pytest-xdist

---

**Autor:** Maribel Diaz Jimenez · [LinkedIn](https://linkedin.com/in/tu-perfil) · [Portafolio](https://github.com/leaden)
