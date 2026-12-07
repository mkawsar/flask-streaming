def test_auth_blueprint_registered(app):
    assert "api_v1.auth" in app.blueprints
    assert app.blueprints["api_v1"].url_prefix == "/api/v1"
