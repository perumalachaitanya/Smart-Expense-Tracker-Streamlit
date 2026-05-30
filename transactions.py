from database import conn

cursor = conn.cursor()

def add_transaction(
    transaction_type,
    amount,
    category,
    description,
    date
):

    cursor.execute(
        """
        INSERT INTO transactions
        (type, amount, category, description, date)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            transaction_type,
            amount,
            category,
            description,
            date
        )
    )

    conn.commit()


def get_transactions():

    cursor.execute(
        """
        SELECT *
        FROM transactions
        """
    )

    return cursor.fetchall()


def delete_transaction(id):

    cursor.execute(
        """
        DELETE FROM transactions
        WHERE id=?
        """,
        (id,)
    )

    conn.commit()