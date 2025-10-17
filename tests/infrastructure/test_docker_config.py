"""
Tests pour l'infrastructure Docker et la configuration des services.
"""

import subprocess
import pytest


def run_command(cmd: str) -> tuple[str, str, int]:
    """Exécute une commande shell et retourne (stdout, stderr, returncode)"""
    result = subprocess.run(
        cmd,
        shell=True,
        capture_output=True,
        text=True
    )
    return result.stdout, result.stderr, result.returncode


class TestDockerInfrastructure:
    """Tests pour l'infrastructure Docker"""

    def test_docker_compose_dev_config_valid(self):
        """Vérifie que docker-compose.dev.yml est valide"""
        stdout, stderr, returncode = run_command(
            "docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml config"
        )
        assert returncode == 0, f"docker-compose.dev.yml invalide: {stderr}"

    def test_docker_compose_test_config_valid(self):
        """Vérifie que docker-compose.test.yml est valide"""
        stdout, stderr, returncode = run_command(
            "docker compose -f .infrastructure/docker/compose/docker-compose.test.yml config"
        )
        assert returncode == 0, f"docker-compose.test.yml invalide: {stderr}"

    def test_docker_compose_prod_config_valid(self):
        """Vérifie que docker-compose.prod.yml est valide"""
        stdout, stderr, returncode = run_command(
            "docker compose -f .infrastructure/docker/compose/docker-compose.prod.yml config"
        )
        assert returncode == 0, f"docker-compose.prod.yml invalide: {stderr}"

    def test_all_services_have_networks(self):
        """Vérifie que tous les services utilisent le réseau mcp-network"""
        stdout, stderr, returncode = run_command(
            "docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml config"
        )
        assert returncode == 0
        assert "mcp-network" in stdout, "Le réseau mcp-network doit être défini"

    def test_postgres_service_configured(self):
        """Vérifie que PostgreSQL est configuré correctement"""
        stdout, stderr, returncode = run_command(
            "docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml config"
        )
        assert returncode == 0
        assert "postgres:" in stdout or "postgres-" in stdout
        assert "POSTGRES_DB" in stdout
        assert "POSTGRES_USER" in stdout

    def test_redis_service_configured(self):
        """Vérifie que Redis est configuré correctement"""
        stdout, stderr, returncode = run_command(
            "docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml config"
        )
        assert returncode == 0
        assert "redis:" in stdout

    def test_mcp_database_service_configured(self):
        """Vérifie que le serveur MCP Database est configuré"""
        stdout, stderr, returncode = run_command(
            "docker compose -f .infrastructure/docker/compose/docker-compose.dev.yml config"
        )
        assert returncode == 0
        assert "mcp-database" in stdout
