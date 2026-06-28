# tests/conftest.py
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.database import Base, get_db
from app.core.redis import get_redis
from app.main import app

engine = create_engine("sqlite:///./test.db", connect_args={"check_same_thread": False})
TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class FakeRedis:
    """Redis simulé pour les tests."""
    def __init__(self):
        self._store = {}
        self._sorted = {}

    def setex(self, key, ttl, value): self._store[key] = value
    def get(self, key): return self._store.get(key)
    def zincrby(self, key, amount, member):
        self._sorted.setdefault(key, {})
        self._sorted[key][member] = self._sorted[key].get(member, 0) + amount
    def zrevrange(self, key, start, stop, withscores=False):
        data = sorted(self._sorted.get(key, {}).items(), key=lambda x: -x[1])
        sliced = data[start:stop+1]
        return sliced if withscores else [k for k, _ in sliced]
    def zrevrank(self, key, member):
        keys = [k for k, _ in sorted(self._sorted.get(key, {}).items(), key=lambda x: -x[1])]
        return keys.index(member) if member in keys else None


fake_redis = FakeRedis()


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    def override_db():
        db = TestingSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_db
    app.dependency_overrides[get_redis] = lambda: fake_redis
    return TestClient(app)
