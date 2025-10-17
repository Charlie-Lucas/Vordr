"""
Tests d'intégration pour la stack complète
"""

import pytest
import os
import time
import psycopg2
import redis


@pytest.fixture(scope="module")
def postgres_connection():
    """Connexion à PostgreSQL pour les tests"""
    conn = psycopg2.connect(os.getenv('DATABASE_URL'))
    yield conn
    conn.close()


@pytest.fixture(scope="module")
def redis_connection():
    """Connexion à Redis pour les tests"""
    redis_url = os.getenv('REDIS_URL', 'redis://:test_redis_password@localhost:6379')
    # Parser l'URL Redis
    r = redis.from_url(redis_url)
    yield r
    r.close()


class TestPostgreSQLIntegration:
    """Tests d'intégration PostgreSQL"""

    def test_postgres_connection(self, postgres_connection):
        """Vérifie que PostgreSQL est accessible"""
        cursor = postgres_connection.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        assert result[0] == 1
        cursor.close()

    def test_postgres_version(self, postgres_connection):
        """Vérifie la version de PostgreSQL"""
        cursor = postgres_connection.cursor()
        cursor.execute("SELECT version()")
        version = cursor.fetchone()[0]
        assert "PostgreSQL" in version
        cursor.close()

    def test_create_and_query_table(self, postgres_connection):
        """Test complet: création table, insert, select"""
        cursor = postgres_connection.cursor()

        # Créer une table de test
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS test_integration (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Insérer des données
        cursor.execute("INSERT INTO test_integration (name) VALUES (%s)", ("test_value",))
        postgres_connection.commit()

        # Requête SELECT
        cursor.execute("SELECT name FROM test_integration WHERE name = %s", ("test_value",))
        result = cursor.fetchone()
        assert result[0] == "test_value"

        # Nettoyage
        cursor.execute("DROP TABLE test_integration")
        postgres_connection.commit()
        cursor.close()

    def test_database_healthcheck(self, postgres_connection):
        """Vérifie le healthcheck PostgreSQL"""
        cursor = postgres_connection.cursor()
        cursor.execute("SELECT pg_is_ready()")
        # pg_is_ready() n'est pas toujours disponible, utiliser une requête simple
        cursor.execute("SELECT 1")
        assert cursor.fetchone()[0] == 1
        cursor.close()


class TestRedisIntegration:
    """Tests d'intégration Redis"""

    def test_redis_connection(self, redis_connection):
        """Vérifie que Redis est accessible"""
        assert redis_connection.ping() is True

    def test_redis_set_get(self, redis_connection):
        """Test SET/GET Redis"""
        redis_connection.set("test_key", "test_value")
        value = redis_connection.get("test_key")
        assert value.decode() == "test_value"
        redis_connection.delete("test_key")

    def test_redis_expiration(self, redis_connection):
        """Test d'expiration de clé"""
        redis_connection.setex("temp_key", 2, "temp_value")  # Expire dans 2 secondes
        assert redis_connection.get("temp_key") is not None

        time.sleep(3)  # Attendre l'expiration
        assert redis_connection.get("temp_key") is None

    def test_redis_hash(self, redis_connection):
        """Test des hash Redis"""
        redis_connection.hset("test_hash", "field1", "value1")
        redis_connection.hset("test_hash", "field2", "value2")

        value1 = redis_connection.hget("test_hash", "field1")
        value2 = redis_connection.hget("test_hash", "field2")

        assert value1.decode() == "value1"
        assert value2.decode() == "value2"

        redis_connection.delete("test_hash")

    def test_redis_list(self, redis_connection):
        """Test des listes Redis"""
        redis_connection.rpush("test_list", "item1", "item2", "item3")

        length = redis_connection.llen("test_list")
        assert length == 3

        items = redis_connection.lrange("test_list", 0, -1)
        assert len(items) == 3
        assert items[0].decode() == "item1"

        redis_connection.delete("test_list")


class TestServicesInteraction:
    """Tests d'interaction entre services"""

    def test_postgres_and_redis_interaction(self, postgres_connection, redis_connection):
        """Test de coordination PostgreSQL + Redis"""
        # Simuler un cache Redis pour une requête PostgreSQL
        cursor = postgres_connection.cursor()

        # Créer une table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS test_cache (
                id SERIAL PRIMARY KEY,
                data VARCHAR(100)
            )
        """)
        cursor.execute("INSERT INTO test_cache (data) VALUES (%s)", ("cached_data",))
        postgres_connection.commit()

        # Simuler mise en cache
        cursor.execute("SELECT data FROM test_cache WHERE id = 1")
        result = cursor.fetchone()

        # Mettre en cache dans Redis
        redis_connection.set("cache:test_cache:1", result[0])

        # Récupérer depuis le cache
        cached_value = redis_connection.get("cache:test_cache:1")
        assert cached_value.decode() == "cached_data"

        # Nettoyage
        cursor.execute("DROP TABLE test_cache")
        postgres_connection.commit()
        cursor.close()
        redis_connection.delete("cache:test_cache:1")

    def test_database_backup_simulation(self, postgres_connection, redis_connection):
        """Simuler un backup avec coordination Redis"""
        # Mettre un lock dans Redis
        lock_key = "backup:lock"
        redis_connection.setex(lock_key, 10, "locked")

        # Vérifier le lock
        is_locked = redis_connection.exists(lock_key)
        assert is_locked == 1

        # Simuler backup (requête simple)
        if is_locked:
            cursor = postgres_connection.cursor()
            cursor.execute("SELECT COUNT(*) FROM pg_tables WHERE schemaname = 'public'")
            table_count = cursor.fetchone()[0]
            cursor.close()

            # Stocker le résultat dans Redis
            redis_connection.set("backup:table_count", str(table_count))

        # Libérer le lock
        redis_connection.delete(lock_key)
        redis_connection.delete("backup:table_count")


class TestPerformance:
    """Tests de performance basiques"""

    def test_postgres_query_performance(self, postgres_connection):
        """Vérifie que les requêtes PostgreSQL sont rapides"""
        cursor = postgres_connection.cursor()

        start_time = time.time()
        cursor.execute("SELECT 1")
        cursor.fetchone()
        end_time = time.time()

        query_time = end_time - start_time
        assert query_time < 1.0  # Doit prendre moins de 1 seconde
        cursor.close()

    def test_redis_operation_performance(self, redis_connection):
        """Vérifie que les opérations Redis sont rapides"""
        start_time = time.time()
        redis_connection.set("perf_test", "value")
        redis_connection.get("perf_test")
        end_time = time.time()

        operation_time = end_time - start_time
        assert operation_time < 0.1  # Doit prendre moins de 100ms

        redis_connection.delete("perf_test")

    def test_bulk_insert_performance(self, postgres_connection):
        """Test de performance pour insertions en masse"""
        cursor = postgres_connection.cursor()

        # Créer table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS test_perf (
                id SERIAL PRIMARY KEY,
                value INTEGER
            )
        """)

        # Insert en masse
        start_time = time.time()
        for i in range(100):
            cursor.execute("INSERT INTO test_perf (value) VALUES (%s)", (i,))
        postgres_connection.commit()
        end_time = time.time()

        insert_time = end_time - start_time
        assert insert_time < 5.0  # 100 inserts en moins de 5 secondes

        # Nettoyage
        cursor.execute("DROP TABLE test_perf")
        postgres_connection.commit()
        cursor.close()


class TestErrorHandling:
    """Tests de gestion d'erreurs"""

    def test_postgres_invalid_query(self, postgres_connection):
        """Vérifie que les requêtes invalides génèrent des erreurs"""
        cursor = postgres_connection.cursor()

        with pytest.raises(Exception):
            cursor.execute("SELECT * FROM table_qui_nexiste_pas")

        # Rollback pour nettoyer l'erreur
        postgres_connection.rollback()
        cursor.close()

    def test_redis_invalid_operation(self, redis_connection):
        """Vérifie la gestion d'erreurs Redis"""
        # Tenter une opération sur une clé qui n'existe pas
        result = redis_connection.get("cle_inexistante")
        assert result is None  # Doit retourner None, pas d'erreur
