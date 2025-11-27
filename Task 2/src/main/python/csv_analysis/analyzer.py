from datetime import datetime
from typing import List, Dict, Tuple, Optional
from itertools import groupby
from collections import Counter
from csv_analysis.model import SalesRecord, SalesRecords


def calculate_total_sales(records: SalesRecords) -> float:
    """Calculate the total sales amount."""
    return sum(r.amount for r in records)


def calculate_total_quantity(records: SalesRecords) -> int:
    """Calculate the total quantity of items sold."""
    return sum(r.quantity for r in records)


def calculate_average_sales(records: SalesRecords) -> float:
    """Calculate the average sales amount per transaction."""
    return calculate_total_sales(records) / len(records) if records else 0.0


def calculate_statistics(records: SalesRecords) -> Dict[str, float]:
    """Calculate comprehensive statistics for sales data."""
    if not records:
        return {
            'total': 0.0, 'average': 0.0, 'min': 0.0, 'max': 0.0,
            'count': 0, 'median': 0.0, 'total_quantity': 0,
            'unique_customers': 0, 'unique_products': 0
        }
    
    amounts = sorted(r.amount for r in records)
    count = len(amounts)
    
    return {
        'total': sum(amounts),
        'average': sum(amounts) / count,
        'min': amounts[0],
        'max': amounts[-1],
        'count': count,
        'median': amounts[count // 2] if count % 2 == 1 else (amounts[count // 2 - 1] + amounts[count // 2]) / 2,
        'total_quantity': sum(r.quantity for r in records),
        'unique_customers': len(set(r.customer_id for r in records if r.customer_id is not None)),
        'unique_products': len(set(r.product for r in records))
    }


def group_sales_by_country(records: SalesRecords) -> Dict[str, List[SalesRecord]]:
    """Group sales records by country."""
    sorted_records = sorted(records, key=lambda r: r.country)
    return {k: list(g) for k, g in groupby(sorted_records, key=lambda r: r.country)}


def group_sales_by_product(records: SalesRecords) -> Dict[str, List[SalesRecord]]:
    """Group sales records by product."""
    sorted_records = sorted(records, key=lambda r: r.product)
    return {k: list(g) for k, g in groupby(sorted_records, key=lambda r: r.product)}


def group_sales_by_month(records: SalesRecords) -> Dict[str, float]:
    """Group and aggregate total sales by year-month."""
    sorted_records = sorted(records, key=lambda r: (r.invoice_date.year, r.invoice_date.month))
    return {
        f"{k[0]}-{k[1]:02d}": sum(r.amount for r in g)
        for k, g in groupby(sorted_records, key=lambda r: (r.invoice_date.year, r.invoice_date.month))
    }


def group_sales_by_day_of_week(records: SalesRecords) -> Dict[str, float]:
    """Group and aggregate total sales by day of week."""
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    sorted_records = sorted(records, key=lambda r: r.invoice_date.weekday())
    
    return {
        days[k]: sum(r.amount for r in g)
        for k, g in groupby(sorted_records, key=lambda r: r.invoice_date.weekday())
    }


def group_sales_by_hour(records: SalesRecords) -> Dict[int, float]:
    """Group and aggregate total sales by hour of day."""
    sorted_records = sorted(records, key=lambda r: r.invoice_date.hour)
    return {
        k: sum(r.amount for r in g)
        for k, g in groupby(sorted_records, key=lambda r: r.invoice_date.hour)
    }


def filter_sales_by_country(records: SalesRecords, country: str) -> List[SalesRecord]:
    """Filter sales records by country."""
    return [r for r in records if r.country == country]


def filter_sales_by_product(records: SalesRecords, product_keyword: str) -> List[SalesRecord]:
    """Filter sales records by product keyword (case-insensitive)."""
    keyword = product_keyword.lower()
    return [r for r in records if keyword in r.product.lower()]


def filter_sales_by_amount_range(
    records: SalesRecords, 
    min_amount: float = 0.0, 
    max_amount: Optional[float] = None
) -> List[SalesRecord]:
    """Filter sales records by amount range."""
    if max_amount is None:
        return [r for r in records if r.amount >= min_amount]
    return [r for r in records if min_amount <= r.amount <= max_amount]


def filter_sales_by_date_range(
    records: SalesRecords,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None
) -> List[SalesRecord]:
    """Filter sales records by date range."""
    start = datetime.strptime(start_date, '%Y-%m-%d') if start_date else None
    end = datetime.strptime(end_date, '%Y-%m-%d') if end_date else None
    
    def in_range(r: SalesRecord) -> bool:
        if start and r.invoice_date < start: return False
        if end and r.invoice_date > end: return False
        return True
    
    return [r for r in records if in_range(r)]


def top_n_products_by_sales(records: SalesRecords, n: int = 10) -> List[Tuple[str, float]]:
    """Get top N products by total sales amount."""
    product_sales = _aggregate_by_key(records, key_fn=lambda r: r.product, value_fn=lambda r: r.amount)
    return sorted(product_sales.items(), key=lambda x: x[1], reverse=True)[:n]


def top_n_products_by_quantity(records: SalesRecords, n: int = 10) -> List[Tuple[str, int]]:
    """Get top N products by total quantity sold."""
    product_qty = _aggregate_by_key(records, key_fn=lambda r: r.product, value_fn=lambda r: r.quantity)
    return sorted(product_qty.items(), key=lambda x: x[1], reverse=True)[:n]


def top_n_countries_by_sales(records: SalesRecords, n: int = 10) -> List[Tuple[str, float]]:
    """Get top N countries by total sales amount."""
    return sorted(calculate_sales_by_country(records).items(), key=lambda x: x[1], reverse=True)[:n]


def top_n_customers_by_sales(records: SalesRecords, n: int = 10) -> List[Tuple[int, float]]:
    """Get top N customers by total sales amount."""
    return sorted(calculate_customer_lifetime_value(records).items(), key=lambda x: x[1], reverse=True)[:n]


def get_min_max_sales(records: SalesRecords) -> Tuple[Optional[SalesRecord], Optional[SalesRecord]]:
    """Get the records with minimum and maximum sales amounts."""
    if not records:
        return (None, None)
    
    return (
        min(records, key=lambda r: r.amount),
        max(records, key=lambda r: r.amount)
    )


def count_by_country(records: SalesRecords) -> Dict[str, int]:
    """Count the number of transactions per country."""
    return dict(Counter(r.country for r in records))


def count_by_product(records: SalesRecords) -> Dict[str, int]:
    """Count the number of transactions per product."""
    return dict(Counter(r.product for r in records))


def _aggregate_by_key(records: SalesRecords, key_fn, value_fn) -> dict:
    """Generic helper to aggregate records by a key function."""
    result = {}
    for r in records:
        key = key_fn(r)
        if key is not None:
            result[key] = result.get(key, 0) + value_fn(r)
    return result


def calculate_sales_by_country(records: SalesRecords) -> Dict[str, float]:
    """Calculate total sales amount per country."""
    return _aggregate_by_key(records, key_fn=lambda r: r.country, value_fn=lambda r: r.amount)


def calculate_quantity_by_country(records: SalesRecords) -> Dict[str, int]:
    """Calculate total quantity sold per country."""
    return _aggregate_by_key(records, key_fn=lambda r: r.country, value_fn=lambda r: r.quantity)


def calculate_average_order_value(records: SalesRecords) -> float:
    """Calculate average order value (total sales / unique invoices)."""
    if not records:
        return 0.0
    
    unique_invoices = len(set(r.invoice_no for r in records))
    return calculate_total_sales(records) / unique_invoices if unique_invoices > 0 else 0.0


def calculate_customer_lifetime_value(records: SalesRecords) -> Dict[int, float]:
    """Calculate total sales per customer (Customer Lifetime Value)."""
    return _aggregate_by_key(records, key_fn=lambda r: r.customer_id, value_fn=lambda r: r.amount)
