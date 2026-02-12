import pandas as pd
from sqlalchemy import create_engine
from app.core.config import DB_URL

engine = create_engine(DB_URL)

def load_booking_data():
    query = "SELECT * FROM bookings"
    return pd.read_sql(query, engine)

def load_booking_id_data(booking_id):
    query = f'SELECT  FROM bookings where id = {booking_id}'
    return pd.read_sql(query, engine)