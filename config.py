import os

class Config:

    SECRET_KEY = "expense_tracker_secret"

    MYSQL_HOST = "localhost"
    MYSQL_USER = "root"
    MYSQL_PASSWORD = "harsh123"
    MYSQL_DB = "expense_tracker"

    MYSQL_CURSORCLASS = "DictCursor"