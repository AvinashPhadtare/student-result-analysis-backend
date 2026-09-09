import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

load_dotenv()


# Create database URL safely.
# URL.create() is used so special characters in the password,
# such as @, do not break the connection.
database_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME"),
)

# Create SQLAlchemy engine
# connect_args forces SSL, which Aiven requires for every connection.
engine = create_engine(
    database_url,
    connect_args={
        "ssl": {"ca": os.getenv("DB_SSL_CA_PATH", "certs/ca.pem")}
    },
)


def get_students():
    """
    Fetch all students from the MySQL students table
    and return the data as a Pandas DataFrame.
    """

    query = text("SELECT * FROM students")

    with engine.connect() as connection:
        df = pd.read_sql(query, connection)

    return df