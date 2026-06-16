## This file defines the Renewal class, which represents a subscription renewal in the application.

class Renewal:
    def __init__(self, id, name, vendor, amount, renewal_date, category, status):
        self.id = id
        self.name = name
        self.vendor = vendor
        self.amount = amount
        self.renewal_date = renewal_date
        self.category = category
        self.status = status
    def to_dict(self):        return {
            'id': self.id,
            'name': self.name,
            'vendor': self.vendor,
            'amount': self.amount,
            'renewal_date': self.renewal_date,
            'category': self.category,
            'status': self.status
        }
    
