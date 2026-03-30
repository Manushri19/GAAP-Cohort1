import os
from sqlalchemy import create_engine, text
from google.cloud.alloydbconnector import Connector

# Initialize the AlloyDB Connector
connector = Connector()

def get_db_engine():
    # These will be passed as environment variables during deployment
    instance_uri = os.environ.get("ALLOYDB_INSTANCE_URI") 
    db_user = os.environ.get("ALLOYDB_USER", "postgres")
    db_pass = os.environ.get("ALLOYDB_PASS")
    db_name = os.environ.get("ALLOYDB_DB", "postgres")
    
    def creator():
        return connector.connect(
            instance_uri, "pg8000", user=db_user, password=db_pass, db=db_name
        )
    return create_engine("postgresql+pg8000://", creator=creator)

engine = get_db_engine()

def get_coffee_inventory():
    """Returns a list of all available coffee beans, their origins, and tasting notes."""
    with engine.connect() as conn:
        query = text("SELECT name, origin_country, tasting_notes, roast_level FROM coffee_inventory")
        results = conn.execute(query).mappings().all()
        return [dict(r) for r in results]

def get_item_prices(coffee_name: str):
    """Fetches the prices for Small, Medium, and Large sizes of a specific coffee."""
    with engine.connect() as conn:
        query = text("""
            SELECT p.small_price, p.medium_price, p.large_price 
            FROM coffee_prices p 
            JOIN coffee_inventory i ON p.coffee_id = i.id 
            WHERE i.name ILIKE :name
        """)
        result = conn.execute(query, {"name": f"%{coffee_name}%"}).mappings().first()
        return dict(result) if result else "Item not found."

def get_toppings():
    """Lists all available coffee additions (toppings) and their respective costs."""
    with engine.connect() as conn:
        query = text("SELECT topping_name, price FROM toppings")
        results = conn.execute(query).mappings().all()
        return [dict(r) for r in results]