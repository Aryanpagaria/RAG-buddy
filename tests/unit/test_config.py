"""Tests for application configuration loading and validation."""

def test_settings_load(settings) -> None:
    """Pydantic settings load from environment/.env with sane defaults."""
    assert settings.app_env == "development"
    assert settings.app_host == "127.0.0.1"
    assert settings.app_port == 8000


def test_cors_origins_list(settings) -> None:
    """CORS origins are parsed into a clean list of strings."""
    origins = settings.cors_origins_list
    assert isinstance(origins, list)
    assert "http://localhost:5173" in origins
    assert all(isinstance(o, str) and o for o in origins)


def test_allowed_url_schemes_list(settings) -> None:
    """Allowed URL schemes are lowercased and split for SSRF allow-listing."""
    schemes = settings.allowed_url_schemes_list
    assert schemes == ["http", "https"]


def test_validate_configuration_passes_in_development(settings) -> None:
    """Default development configuration passes validation without secrets."""
    settings.validate_configuration()  # must not raise


def test_validate_configuration_rejects_default_secrets_in_production(
    settings,
) -> None:
    """Production-like environments refuse default secret values."""
    settings.app_env = "production"
    settings.secret_key = "dev-only-change-me"
    settings.jwt_secret_key = "dev-only-change-me"
    try:
        settings.validate_configuration()
        raise AssertionError("expected ValueError for default secrets")
    except ValueError as exc:
        assert "SECRET_KEY" in str(exc) or "JWT_SECRET_KEY" in str(exc)
    finally:
        settings.app_env = "development"


def test_validate_configuration_rejects_bad_database_url(settings) -> None:
    """DATABASE_URL must use a postgresql scheme."""
    settings.database_url = "sqlite:///./test.db"
    try:
        settings.validate_configuration()
        raise AssertionError("expected ValueError for non-postgresql URL")
    except ValueError:
        pass
    finally:
        settings.database_url = (
            "postgresql+psycopg2://raguser:ragpass@localhost:5432/ragdb"
        )
