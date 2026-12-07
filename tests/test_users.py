def test_users_blueprint_registered(app):
    assert "api_v1.users" in app.blueprints
    assert app.blueprints["api_v1"].url_prefix == "/api/v1"
