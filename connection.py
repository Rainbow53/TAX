"""Database connection. Credentials come from environment variables,
never from the source code. Works with your own DB_* variables or with the
MYSQL_ADDON_* variables that a Clever Cloud MySQL add-on provides."""
import os

import pymysql


def _env(*names, default=None):
    for name in names:
        value = os.environ.get(name)
        if value:
            return value
    if default is not None:
        return default
    raise RuntimeError("Missing environment variable: " + " or ".join(names))


def get_connection():
    return pymysql.connect(
        host=_env("DB_HOST", "MYSQL_ADDON_HOST", default="localhost"),
        port=int(_env("DB_PORT", "MYSQL_ADDON_PORT", default="3306")),
        user=_env("DB_USER", "MYSQL_ADDON_USER"),
        password=_env("DB_PASSWORD", "MYSQL_ADDON_PASSWORD"),
        database=_env("DB_NAME", "MYSQL_ADDON_DB"),
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=8,
        read_timeout=15,
        write_timeout=15,
    )