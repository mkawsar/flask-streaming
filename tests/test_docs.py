def test_openapi_spec(client):
    response = client.get("/openapi.yaml")

    assert response.status_code == 200
    assert "openapi: 3.0.3" in response.get_data(as_text=True)
    assert "User Management API" in response.get_data(as_text=True)


def test_swagger_ui(client):
    response = client.get("/docs/")

    assert response.status_code == 200
    assert "swagger-ui" in response.get_data(as_text=True)
