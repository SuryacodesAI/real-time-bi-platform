import pandas as pd
import psycopg2


def connect_to_redshift():

    conn = psycopg2.connect(
        host="localhost",
        port="5439",
        database="analytics",
        user="admin",
        password="password"
    )

    return conn


def load_csv_to_redshift(csv_file):

    conn = connect_to_redshift()
    cursor = conn.cursor()

    df = pd.read_csv(csv_file)

    for _, row in df.iterrows():

        cursor.execute(
            """
            INSERT INTO analytics.sales
            (
                invoice_no,
                stock_code,
                description,
                quantity,
                unit_price,
                revenue,
                customer_id,
                country
            )
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """,
            (
                row["invoice_no"],
                row["stock_code"],
                row["description"],
                row["quantity"],
                row["unit_price"],
                row["revenue"],
                row["customer_id"],
                row["country"],
            ),
        )

    conn.commit()
    cursor.close()
    conn.close()


if __name__ == "__main__":

    load_csv_to_redshift("data/processed/processed_sales.csv")