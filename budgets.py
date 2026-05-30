from database import conn

cursor = conn.cursor()

def add_budget(category, amount):

    cursor.execute(
        """
        INSERT INTO budgets(category, limit_amount)
        VALUES (?, ?)
        """,
        (category, amount)
    )

    conn.commit()


def get_budgets():

    cursor.execute(
        """
        SELECT * FROM budgets
        """
    )

    return cursor.fetchall()


def get_budget_by_category(category):

    cursor.execute(
        """
        SELECT limit_amount
        FROM budgets
        WHERE category=?
        """,
        (category,)
    )

    return cursor.fetchone()


def delete_budget(id):

    cursor.execute(
        """
        DELETE FROM budgets
        WHERE id=?
        """,
        (id,)
    )

    conn.commit()