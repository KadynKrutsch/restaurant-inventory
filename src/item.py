from datetime import date
# Date for expiration dates, easier to compare dates as a date vs as a string

class InventoryItem:
    # Class for items in the restaurant inventory

    def __init__(self, name: str, quantity: int, category: str, expiration_date: date):
        # Constructor
        if not name or not name.strip():
            raise ValueError("Name cannot be emtpy.")
        if quantity <= 0:
            raise ValueError("Quantity cannot be zero or negative.")
        self.name = name
        self.quantity = quantity
        self.category = category
        self.expiration_date = expiration_date

    def days_until_expiration(self, reference_date: date | None = None) -> int:
        # Returns the number of days left before expiration date
        today = reference_date or date.today()
        return (self.expiration_date - today).days

    def is_expired(self, reference_date: date | None = None) -> bool:
        # Returns true if the item is past its expiration date
        return self.days_until_expiration(reference_date) < 0

    def __repr__(self) -> str:
        return (
            f"InventoryItem(name={self.name!r}, quantity={self.quantity}, category={self.category!r}, expiration_date={self.expiration_date.isoformat()})"
        )