import pandas as pd
from database import conn

def get_dataframe():

    query = """
    SELECT *
    FROM transactions
    """

    df = pd.read_sql(
        query,
        conn
    )

    return df