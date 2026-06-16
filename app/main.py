## This is the main entry point of the application. It initializes the database connection, creates the necessary tables, and sets up the RenewalRepository to manage subscription renewals. The application can 

from config.database import create_tables, get_db_connection
from models.renewal import Renewal
from repositories.renewal_repository import RenewalRepository


create_tables()

db = get_db_connection()
repo = RenewalRepository(db)

new_renewal = Renewal(None, "Netflix Subscription", "Netflix", 15.99, "2024-07-01", "Entertainment", "Active")
repo.add_renewal(new_renewal)

renewals = repo.get_all_renewals()
for renewal in renewals:
    print(renewal.to_dict())

db.close()