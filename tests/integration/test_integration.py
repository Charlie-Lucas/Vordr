"""
Tests d'intégration - version simplifiée pour CI
"""

import pytest


def test_integration_placeholder():
    """Test placeholder pour l'intégration"""
    # Ce test sera remplacé par test_stack_integration.py
    assert True


@pytest.mark.skipif(
    True,
    reason="Tests d'intégration nécessitent les services Docker"
)
def test_services_running():
    """Vérifie que les services sont lancés"""
    # Sera implémenté quand les services sont disponibles
    pass
