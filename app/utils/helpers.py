from sqlalchemy import select, literal
from sqlalchemy.exc import OperationalError
import time


def wait_for_db(app):
    from app import db
    with app.app_context():
        connected = False
        while not connected:
            try:
                db.session.execute(select(literal(1)))
                connected = True
            except OperationalError:
                print("Database not ready, waiting...")
                time.sleep(2)
