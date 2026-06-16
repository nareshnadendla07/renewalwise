## This file defines the RenewalRepository class, which provides methods to interact with the renewals table in the database. It includes methods to retrieve all renewals, get a specific renewal by ID, and add a new renewal to the database.
from models.renewal import Renewal

## The RenewalRepository class provides methods to interact with the renewals table in the database.
class RenewalRepository:
    ## Initializes the repository with a database connection.
    def __init__(self, db):
        self.db = db

    ## Retrieves all renewals from the database and returns them as a list of Renewal objects.
    def get_all_renewals(self):
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM renewals")
        rows = cursor.fetchall()
        result = []
        for row in rows:
            renewal = Renewal(*row)
            result.append(renewal)

        return result
    ## Retrieves a specific renewal by its ID. If the renewal exists, it returns a Renewal object; otherwise, it returns None.
    def get_renewal_by_id(self, id):
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM renewals WHERE id = ?", (id,))
        row = cursor.fetchone()
        return Renewal(*row) if row else None    
        
    ## Adds a new renewal to the database. It takes a Renewal object as input and inserts its details into the renewals table. After executing the insert statement, it commits the transaction to save the changes to the database.
    def add_renewal(self, renewal):
        cursor = self.db.cursor()
        cursor.execute(
            "INSERT INTO renewals (name, vendor, amount, renewal_date, category, status) VALUES (?, ?, ?, ?, ?, ?)",
            (renewal.name, renewal.vendor, renewal.amount, renewal.renewal_date, renewal.category, renewal.status)
        )
        self.db.commit()