"""The deploy files agree with each other and with the server they deploy."""

from pathlib import Path

from fastapi.testclient import TestClient

from app.main import create_app

ROOT = Path(__file__).parent.parent
DOCKERFILE = (ROOT / "Dockerfile").read_text(encoding="utf-8")
BLUEPRINT = (ROOT / "render.yaml").read_text(encoding="utf-8")


def blueprint_field(name: str) -> str:
    for line in BLUEPRINT.splitlines():
        key, _, value = line.strip().removeprefix("- ").partition(":")
        if key == name:
            return value.strip()
    raise AssertionError(f"render.yaml has no field {name!r}")


def test_blueprint_is_a_free_docker_service_deployed_from_main():
    assert blueprint_field("runtime") == "docker"
    assert blueprint_field("plan") == "free"
    assert blueprint_field("branch") == "main"
    assert blueprint_field("autoDeployTrigger") == "checksPass"


def test_blueprint_health_check_is_a_working_route():
    response = TestClient(create_app()).get(blueprint_field("healthCheckPath"))
    assert response.status_code == 200


def test_image_serves_the_app_on_the_port_render_sets():
    assert "--host 0.0.0.0 --port ${PORT}" in DOCKERFILE
    assert "uvicorn app.main:app" in DOCKERFILE


def test_image_contains_what_the_server_reads():
    for folder in ("src", "app", "results"):
        assert f"COPY --chown=user {folder} " in DOCKERFILE


def test_ci_runs_on_main_so_render_can_deploy():
    ci = (ROOT / ".github" / "workflows" / ".ci.yml").read_text(encoding="utf-8")
    assert "branches: [develop, main]" in ci
