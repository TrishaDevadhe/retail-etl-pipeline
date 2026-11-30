
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL


# Locate project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Do not overwrite environment variables injected by Docker/Airflow
load_dotenv(PROJECT_ROOT / ".env", override=False)


def get_sqlserver_engine():
    """Create SQL Server source database engine."""

    host = os.getenv("SQLSERVER_HOST", "localhost")
    port = os.getenv("SQLSERVER_PORT", "1433")

    user = os.getenv("SQLSERVER_USER")
    password = os.getenv("SQLSERVER_PASSWORD")

    if user and password:
        # SQL authentication: Windows or Docker
        connection_string = (
            "DRIVER={ODBC Driver 18 for SQL Server};"
            f"SERVER={host},{port};"
            "DATABASE=retail_ops_db;"
            f"UID={user};"
            f"PWD={password};"
            "TrustServerCertificate=yes;"
        )
    else:
        # Existing Windows Trusted Authentication
        connection_string = (
            "DRIVER={ODBC Driver 18 for SQL Server};"
            f"SERVER={host};"
            "DATABASE=retail_ops_db;"
            "Trusted_Connection=yes;"
            "TrustServerCertificate=yes;"
        )

    connection_url = URL.create(
        "mssql+pyodbc",
        query={"odbc_connect": connection_string}
    )

    return create_engine(
        connection_url,
        fast_executemany=True,
        pool_pre_ping=True
    )


def get_postgres_engine():
    """Create PostgreSQL destination database engine."""

    required_variables = [
        "POSTGRES_DB",
        "POSTGRES_USER",
        "POSTGRES_PASSWORD"
    ]

    missing = [
        variable for variable in required_variables
        if not os.getenv(variable)
    ]

    if missing:
        raise RuntimeError(
            f"Missing environment variables: {missing}"
        )

    connection_url = URL.create(
        "postgresql+psycopg2",
        username=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5434")),
        database=os.getenv("POSTGRES_DB")
    )

    return create_engine(
        connection_url,
        pool_pre_ping=True
    )
