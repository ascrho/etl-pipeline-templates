"""
Unified database connector supporting Oracle, SQL Server, and PostgreSQL.
Provides a consistent interface for querying across different database engines.
"""

import logging
from typing import Any

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

logger = logging.getLogger(__name__)


class DatabaseConnector:
    """Multi-database connector with unified query interface."""

    def __init__(self, engine: Engine, db_type: str):
        self._engine = engine
        self._db_type = db_type

    @classmethod
    def postgres(cls, host: str, port: int, database: str, user: str, password: str) -> "DatabaseConnector":
        url = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}"
        engine = create_engine(url)
        logger.info("PostgreSQL connection configured: %s:%d/%s", host, port, database)
        return cls(engine, "postgresql")

    @classmethod
    def oracle(cls, host: str, port: int, service: str, user: str, password: str) -> "DatabaseConnector":
        url = f"oracle+oracledb://{user}:{password}@{host}:{port}/?service_name={service}"
        engine = create_engine(url)
        logger.info("Oracle connection configured: %s:%d/%s", host, port, service)
        return cls(engine, "oracle")

    @classmethod
    def mssql(cls, host: str, port: int, database: str, user: str, password: str) -> "DatabaseConnector":
        url = f"mssql+pymssql://{user}:{password}@{host}:{port}/{database}"
        engine = create_engine(url)
        logger.info("SQL Server connection configured: %s:%d/%s", host, port, database)
        return cls(engine, "mssql")

    def query(self, sql: str, params: dict[str, Any] | None = None) -> pd.DataFrame:
        """Execute a SQL query and return results as a DataFrame."""
        with self._engine.connect() as conn:
            return pd.read_sql(text(sql), conn, params=params)

    def execute(self, sql: str, params: dict[str, Any] | None = None) -> None:
        """Execute a SQL statement (INSERT, UPDATE, DELETE)."""
        with self._engine.connect() as conn:
            conn.execute(text(sql), params or {})
            conn.commit()

    def test_connection(self) -> bool:
        """Test if the database connection is alive."""
        try:
            test_queries = {
                "postgresql": "SELECT 1",
                "oracle": "SELECT 1 FROM DUAL",
                "mssql": "SELECT 1",
            }
            self.query(test_queries[self._db_type])
            logger.info("Connection test passed (%s)", self._db_type)
            return True
        except Exception as e:
            logger.error("Connection test failed (%s): %s", self._db_type, e)
            return False

    @property
    def engine(self) -> Engine:
        return self._engine

    @property
    def db_type(self) -> str:
        return self._db_type
