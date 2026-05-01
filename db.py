import pandas as pd
from sqlalchemy import create_engine

def csv_to_sqlite(csv_file, db_name="data.db"):
    df = pd.read_csv(csv_file)

    engine = create_engine(f"sqlite:///{db_name}")
    table_name = "data_table"

    df.to_sql(table_name, engine, if_exists="replace", index=False)

    return engine, table_name