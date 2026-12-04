from django.test import Client


def test_home_page_returns_project_landing_page() -> None:
    response = Client().get("/")

    assert response.status_code == 200
    assert b"RAGUP" in response.content
    assert b"Phase 2" in response.content
