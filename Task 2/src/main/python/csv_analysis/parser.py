import csv
import logging
from datetime import datetime
from typing import List, Iterator, Optional

from csv_analysis.model import SalesRecord, SalesRecords

logger = logging.getLogger(__name__)


def _parse_datetime(date_str: str) -> Optional[datetime]:
    """Parse datetime string supporting multiple common formats."""
    datetime_formats = [
        '%Y-%m-%d %H:%M:%S',   # 2010-12-01 08:26:00
        '%Y-%m-%d %H:%M:%S.%f', # 2010-12-01 08:26:00.000000
        '%m/%d/%Y %H:%M',      # 12/1/2010 8:26
        '%d/%m/%Y %H:%M',      # 01/12/2010 08:26
        '%Y-%m-%d',            # 2010-12-01
        '%m/%d/%Y',            # 12/1/2010
        '%d-%m-%Y',            # 01-12-2010
    ]
    
    for fmt in datetime_formats:
        try:
            return datetime.strptime(date_str.strip(), fmt)
        except ValueError:
            continue
    
    return None


def _parse_row(row: dict) -> Optional[SalesRecord]:
    """Parse a single CSV row into a SalesRecord."""
    try:
        invoice_date_str = row.get('InvoiceDate', '')
        parsed_date = _parse_datetime(invoice_date_str)
        if parsed_date is None:
            logger.debug(f"Could not parse date: {invoice_date_str}")
            return None
        
        quantity = int(float(row.get('Quantity', 0)))
        unit_price = float(row.get('UnitPrice', 0))
        amount = quantity * unit_price
        
        customer_id_str = row.get('CustomerID', '').strip()
        customer_id = int(float(customer_id_str)) if customer_id_str else None
        
        invoice_no = str(row.get('InvoiceNo', '')).strip()
        stock_code = str(row.get('StockCode', '')).strip()
        product = row.get('Description', '').strip() if row.get('Description') else 'Unknown'
        country = row.get('Country', 'Unknown').strip()
        
        return SalesRecord(
            invoice_no=invoice_no,
            stock_code=stock_code,
            product=product,
            quantity=quantity,
            invoice_date=parsed_date,
            unit_price=unit_price,
            customer_id=customer_id,
            country=country,
            amount=amount
        )
    except (ValueError, KeyError, TypeError) as e:
        logger.debug(f"Skipping malformed row: {e}")
        return None


def _open_csv_file(file_path: str):
    """Open a CSV file with automatic encoding detection (UTF-8 with latin-1 fallback)."""
    try:
        return open(file_path, mode='r', encoding='utf-8', newline='')
    except FileNotFoundError:
        raise
    except Exception:
        # Fallback to latin-1 for files with special characters
        return open(file_path, mode='r', encoding='latin-1', newline='')


def parse_csv(file_path: str, valid_sales_only: bool = True) -> SalesRecords:
    """Parse a CSV file and return a list of SalesRecord objects."""
    records: SalesRecords = []
    skipped_count = 0
    
    try:
        with _open_csv_file(file_path) as file:
            reader = csv.DictReader(file)
            
            for row in reader:
                record = _parse_row(row)
                if record is not None:
                    if valid_sales_only and not record.is_valid_sale:
                        skipped_count += 1
                        continue
                    records.append(record)
                else:
                    skipped_count += 1
                    
    except FileNotFoundError:
        logger.error(f"File not found: {file_path}")
        raise
    except Exception as e:
        logger.error(f"Error reading CSV file: {e}")
        raise

    logger.info(f"Successfully parsed {len(records):,} records from {file_path}")
    if skipped_count > 0:
        logger.info(f"Skipped {skipped_count:,} invalid/return records")
    
    return records


def parse_csv_lazy(file_path: str, valid_sales_only: bool = True) -> Iterator[SalesRecord]:
    """Lazily parse a CSV file, yielding SalesRecord objects."""
    try:
        with _open_csv_file(file_path) as file:
            reader = csv.DictReader(file)
            
            for row in reader:
                record = _parse_row(row)
                if record is not None:
                    if valid_sales_only and not record.is_valid_sale:
                        continue
                    yield record
                    
    except FileNotFoundError:
        logger.error(f"File not found: {file_path}")
        raise
