import pytest
from data.db.pg_client import PostgresClient
from data.db.ch_client import ClickHouseClient
from data.db.redis_client import RedisClient

@pytest.fixture(scope="module")
def pg_client():
    client = PostgresClient()
    yield client
    client.close()

@pytest.fixture(scope="module")
def ch_client():
    client = ClickHouseClient()
    yield client
    client.close()

@pytest.fixture(scope="module")
def redis_client():
    client = RedisClient()
    yield client
    client.close()

def test_pg_connection(pg_client):
    """测试PG连接正常"""
    result = pg_client.execute_query("SELECT 1 as num")
    assert result[0]["num"] == 1

def test_redis_set_get(redis_client):
    """测试Redis读写正常"""
    redis_client.set("test_key", "test_value", ex=60)
    assert redis_client.get("test_key") == "test_value"
    assert redis_client.exists("test_key") is True