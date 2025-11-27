from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional, TypeAlias


@dataclass(frozen=True)
class SalesRecord:
    """
    Immutable data model representing a single sales transaction.
    
    Attributes:
        invoice_no: Unique invoice number.
        stock_code: Product stock code.
        product: Product description.
        quantity: Number of units sold.
        invoice_date: Transaction timestamp.
        unit_price: Price per unit (GBP).
        customer_id: Unique customer identifier.
        country: Customer country.
        amount: Total transaction amount.
    """
    invoice_no: str
    stock_code: str
    product: str
    quantity: int
    invoice_date: datetime
    unit_price: float
    customer_id: Optional[int]
    country: str
    amount: float  # Calculated: quantity * unit_price

    def __str__(self) -> str:
        return f"{self.product[:50]} - £{self.amount:.2f} [{self.country}]"

    @property
    def is_valid_sale(self) -> bool:
        """Check if this is a valid sale (positive quantity and amount)."""
        return self.quantity > 0 and self.amount > 0


SalesRecords: TypeAlias = List[SalesRecord]
