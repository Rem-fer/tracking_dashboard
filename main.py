
from db import get_connection
import psycopg2


def get_spending(time_period, account_type, week=None, year=None):
    """Version with modifiable week and year """
    conn = get_connection()
    cursor = conn.cursor()
    try:
        if week and year:
            cursor.execute(f"""
                SELECT SUM(amount) FROM finance.{account_type}_spending
                WHERE EXTRACT(WEEK FROM transaction_date) = %s
                AND EXTRACT(YEAR FROM transaction_date) = %s
            """, (week, year))
        else:
            cursor.execute(f"""
                SELECT SUM(amount) FROM finance.{account_type}_spending
                WHERE transaction_date >= date_trunc(%s, current_date)
            """, (time_period,))

        result = cursor.fetchone()
        return result[0] if result and result[0] else None
    except psycopg2.Error as e:
        print(f"Failed to get spending: {e}")
    finally:
        cursor.close()


print(get_spending('week','debit',19, 2026))
print(get_spending('week','credit',19, 2026))