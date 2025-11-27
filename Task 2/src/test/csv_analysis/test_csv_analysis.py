"""
Unit tests for the CSV analysis module.

Tests cover:
- CSV parsing with various datetime formats
- All analytical functions (aggregation, grouping, filtering)
- Edge cases (empty data, single record)
- Statistical calculations
- New Online Retail dataset specific features
"""

import unittest
import tempfile
import os
from datetime import datetime

from csv_analysis.model import SalesRecord
from csv_analysis.parser import parse_csv, _parse_datetime
from csv_analysis.analyzer import (
    calculate_total_sales,
    calculate_total_quantity,
    calculate_average_sales,
    calculate_statistics,
    calculate_average_order_value,
    group_sales_by_country,
    group_sales_by_month,
    group_sales_by_day_of_week,
    filter_sales_by_country,
    filter_sales_by_product,
    filter_sales_by_amount_range,
    top_n_products_by_sales,
    top_n_products_by_quantity,
    top_n_countries_by_sales,
    top_n_customers_by_sales,
    get_min_max_sales,
    count_by_country,
    calculate_sales_by_country,
    calculate_customer_lifetime_value,
)


class TestSalesRecordModel(unittest.TestCase):
    """Tests for the SalesRecord data model."""
    
    def test_sales_record_creation(self):
        """Test creating a SalesRecord instance."""
        record = SalesRecord(
            invoice_no="536365",
            stock_code="85123A",
            product="WHITE HANGING HEART T-LIGHT HOLDER",
            quantity=6,
            invoice_date=datetime(2010, 12, 1, 8, 26),
            unit_price=2.55,
            customer_id=17850,
            country="United Kingdom",
            amount=15.30
        )
        self.assertEqual(record.product, "WHITE HANGING HEART T-LIGHT HOLDER")
        self.assertEqual(record.amount, 15.30)
        self.assertEqual(record.country, "United Kingdom")

    def test_sales_record_immutability(self):
        """Test that SalesRecord is immutable (frozen=True)."""
        record = SalesRecord(
            invoice_no="536365",
            stock_code="85123A",
            product="Test Product",
            quantity=1,
            invoice_date=datetime(2010, 12, 1),
            unit_price=10.0,
            customer_id=12345,
            country="UK",
            amount=10.0
        )
        with self.assertRaises(AttributeError):
            record.amount = 200.0

    def test_sales_record_is_valid_sale(self):
        """Test is_valid_sale property."""
        valid_record = SalesRecord(
            invoice_no="1", stock_code="A", product="P",
            quantity=5, invoice_date=datetime.now(),
            unit_price=10.0, customer_id=1, country="UK", amount=50.0
        )
        invalid_record = SalesRecord(
            invoice_no="1", stock_code="A", product="P",
            quantity=-5, invoice_date=datetime.now(),
            unit_price=10.0, customer_id=1, country="UK", amount=-50.0
        )
        
        self.assertTrue(valid_record.is_valid_sale)
        self.assertFalse(invalid_record.is_valid_sale)

    def test_sales_record_str(self):
        """Test string representation of SalesRecord."""
        record = SalesRecord(
            invoice_no="536365",
            stock_code="85123A",
            product="Widget",
            quantity=1,
            invoice_date=datetime(2010, 12, 1),
            unit_price=99.99,
            customer_id=12345,
            country="Germany",
            amount=99.99
        )
        self.assertIn("Widget", str(record))
        self.assertIn("99.99", str(record))
        self.assertIn("Germany", str(record))


class TestDatetimeParsing(unittest.TestCase):
    """Tests for datetime parsing helper function."""
    
    def test_parse_datetime_standard(self):
        """Test parsing YYYY-MM-DD HH:MM:SS format."""
        result = _parse_datetime("2010-12-01 08:26:00")
        self.assertEqual(result, datetime(2010, 12, 1, 8, 26, 0))

    def test_parse_datetime_us_format(self):
        """Test parsing M/D/YYYY H:MM format."""
        result = _parse_datetime("12/1/2010 8:26")
        self.assertEqual(result, datetime(2010, 12, 1, 8, 26))

    def test_parse_datetime_date_only(self):
        """Test parsing YYYY-MM-DD format."""
        result = _parse_datetime("2023-01-15")
        self.assertEqual(result, datetime(2023, 1, 15))

    def test_parse_datetime_invalid(self):
        """Test parsing invalid datetime returns None."""
        result = _parse_datetime("invalid-datetime")
        self.assertIsNone(result)


class TestCSVParsing(unittest.TestCase):
    """Tests for CSV parsing functionality."""
    
    def setUp(self):
        """Create a temporary CSV file for testing."""
        self.temp_file = tempfile.NamedTemporaryFile(
            mode='w', 
            suffix='.csv', 
            delete=False,
            encoding='utf-8'
        )
        self.temp_file.write("InvoiceNo,StockCode,Description,Quantity,InvoiceDate,UnitPrice,CustomerID,Country\n")
        self.temp_file.write("536365,85123A,WHITE HEART HOLDER,6,2010-12-01 08:26:00,2.55,17850,United Kingdom\n")
        self.temp_file.write("536366,71053,WHITE METAL LANTERN,8,2010-12-01 08:30:00,3.39,17850,Germany\n")
        self.temp_file.write("536367,84406B,CREAM CUPID HEARTS,10,2010-12-01 08:35:00,2.75,17851,France\n")
        self.temp_file.close()
        self.test_csv_path = self.temp_file.name

    def tearDown(self):
        """Clean up temporary file."""
        if os.path.exists(self.test_csv_path):
            os.remove(self.test_csv_path)

    def test_parse_csv_returns_correct_count(self):
        """Test that parsing returns correct number of records."""
        records = parse_csv(self.test_csv_path)
        self.assertEqual(len(records), 3)

    def test_parse_csv_correct_values(self):
        """Test that parsed values are correct."""
        records = parse_csv(self.test_csv_path)
        self.assertEqual(records[0].product, "WHITE HEART HOLDER")
        self.assertEqual(records[0].quantity, 6)
        self.assertEqual(records[0].unit_price, 2.55)
        self.assertEqual(records[0].amount, 6 * 2.55)
        self.assertEqual(records[0].country, "United Kingdom")

    def test_parse_csv_calculates_amount(self):
        """Test that amount is correctly calculated."""
        records = parse_csv(self.test_csv_path)
        for record in records:
            expected_amount = record.quantity * record.unit_price
            self.assertAlmostEqual(record.amount, expected_amount, places=2)

    def test_parse_csv_file_not_found(self):
        """Test that FileNotFoundError is raised for missing file."""
        with self.assertRaises(FileNotFoundError):
            parse_csv("nonexistent_file.csv")


class TestAnalyzerFunctions(unittest.TestCase):
    """Tests for analyzer functions."""
    
    def setUp(self):
        """Set up test data."""
        self.records = [
            SalesRecord("INV001", "A1", "Product A", 10, datetime(2010, 12, 1, 10, 0), 5.0, 1001, "United Kingdom", 50.0),
            SalesRecord("INV002", "B1", "Product B", 5, datetime(2010, 12, 1, 11, 0), 20.0, 1002, "Germany", 100.0),
            SalesRecord("INV003", "A1", "Product A", 8, datetime(2010, 12, 15, 9, 0), 5.0, 1001, "United Kingdom", 40.0),
            SalesRecord("INV004", "C1", "Product C", 3, datetime(2011, 1, 5, 14, 0), 50.0, 1003, "France", 150.0),
            SalesRecord("INV005", "D1", "Product D", 20, datetime(2011, 1, 10, 16, 0), 2.5, 1002, "Germany", 50.0),
        ]

    def test_calculate_total_sales(self):
        """Test total sales calculation."""
        total = calculate_total_sales(self.records)
        self.assertEqual(total, 390.0)  # 50 + 100 + 40 + 150 + 50

    def test_calculate_total_quantity(self):
        """Test total quantity calculation."""
        total_qty = calculate_total_quantity(self.records)
        self.assertEqual(total_qty, 46)  # 10 + 5 + 8 + 3 + 20

    def test_calculate_average_sales(self):
        """Test average sales calculation."""
        avg = calculate_average_sales(self.records)
        self.assertEqual(avg, 78.0)  # 390 / 5

    def test_calculate_statistics(self):
        """Test comprehensive statistics calculation."""
        stats = calculate_statistics(self.records)
        self.assertEqual(stats['total'], 390.0)
        self.assertEqual(stats['average'], 78.0)
        self.assertEqual(stats['min'], 40.0)
        self.assertEqual(stats['max'], 150.0)
        self.assertEqual(stats['count'], 5)
        self.assertEqual(stats['total_quantity'], 46)
        self.assertEqual(stats['unique_customers'], 3)
        self.assertEqual(stats['unique_products'], 4)

    def test_calculate_average_order_value(self):
        """Test average order value calculation."""
        aov = calculate_average_order_value(self.records)
        # 5 unique invoices, total 390
        self.assertEqual(aov, 78.0)

    def test_group_sales_by_country(self):
        """Test grouping by country."""
        grouped = group_sales_by_country(self.records)
        self.assertEqual(len(grouped), 3)
        self.assertEqual(len(grouped["United Kingdom"]), 2)
        self.assertEqual(len(grouped["Germany"]), 2)
        self.assertEqual(len(grouped["France"]), 1)

    def test_group_sales_by_month(self):
        """Test grouping by month."""
        monthly = group_sales_by_month(self.records)
        self.assertIn("2010-12", monthly)
        self.assertIn("2011-01", monthly)
        self.assertEqual(monthly["2010-12"], 190.0)  # 50 + 100 + 40
        self.assertEqual(monthly["2011-01"], 200.0)  # 150 + 50

    def test_group_sales_by_day_of_week(self):
        """Test grouping by day of week."""
        daily = group_sales_by_day_of_week(self.records)
        # All test records have days, check we get results
        self.assertTrue(len(daily) > 0)
        self.assertTrue(all(day in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'] for day in daily.keys()))

    def test_filter_sales_by_country(self):
        """Test filtering by country."""
        uk_sales = filter_sales_by_country(self.records, "United Kingdom")
        self.assertEqual(len(uk_sales), 2)
        self.assertTrue(all(r.country == "United Kingdom" for r in uk_sales))

    def test_filter_sales_by_product(self):
        """Test filtering by product keyword."""
        product_a = filter_sales_by_product(self.records, "Product A")
        self.assertEqual(len(product_a), 2)
        
        # Case insensitive
        product_a_lower = filter_sales_by_product(self.records, "product a")
        self.assertEqual(len(product_a_lower), 2)

    def test_filter_sales_by_amount_range(self):
        """Test filtering by amount range."""
        filtered = filter_sales_by_amount_range(self.records, min_amount=50.0, max_amount=100.0)
        self.assertEqual(len(filtered), 3)  # 50, 100, 50
        self.assertTrue(all(50.0 <= r.amount <= 100.0 for r in filtered))

    def test_filter_sales_by_amount_no_max(self):
        """Test filtering by minimum amount only."""
        filtered = filter_sales_by_amount_range(self.records, min_amount=100.0)
        self.assertEqual(len(filtered), 2)  # 100, 150

    def test_top_n_products_by_sales(self):
        """Test top N products by sales."""
        top = top_n_products_by_sales(self.records, n=2)
        self.assertEqual(len(top), 2)
        # Product C should be first with 150
        self.assertEqual(top[0][0], "Product C")
        self.assertEqual(top[0][1], 150.0)

    def test_top_n_products_by_quantity(self):
        """Test top N products by quantity."""
        top = top_n_products_by_quantity(self.records, n=2)
        self.assertEqual(len(top), 2)
        # Product D should be first with 20 units
        self.assertEqual(top[0][0], "Product D")
        self.assertEqual(top[0][1], 20)

    def test_top_n_countries_by_sales(self):
        """Test top N countries by sales."""
        top = top_n_countries_by_sales(self.records, n=3)
        self.assertEqual(len(top), 3)
        # Germany: 100 + 50 = 150, France: 150, UK: 90
        # Germany and France are tied at 150
        top_countries = [c[0] for c in top]
        top_amounts = [c[1] for c in top]
        self.assertIn("Germany", top_countries)
        self.assertIn("France", top_countries)
        self.assertEqual(top_amounts[0], 150.0)  # Highest is 150
        self.assertEqual(top_amounts[-1], 90.0)  # UK is last with 90

    def test_top_n_customers_by_sales(self):
        """Test top N customers by sales."""
        top = top_n_customers_by_sales(self.records, n=2)
        self.assertEqual(len(top), 2)
        # Customer 1002: 100 + 50 = 150
        # Customer 1003: 150
        # Customer 1001: 50 + 40 = 90

    def test_get_min_max_sales(self):
        """Test getting min and max sales records."""
        min_rec, max_rec = get_min_max_sales(self.records)
        self.assertIsNotNone(min_rec)
        self.assertIsNotNone(max_rec)
        self.assertEqual(min_rec.amount, 40.0)
        self.assertEqual(max_rec.amount, 150.0)

    def test_count_by_country(self):
        """Test counting by country."""
        counts = count_by_country(self.records)
        self.assertEqual(counts["United Kingdom"], 2)
        self.assertEqual(counts["Germany"], 2)
        self.assertEqual(counts["France"], 1)

    def test_calculate_sales_by_country(self):
        """Test sales totals by country."""
        totals = calculate_sales_by_country(self.records)
        self.assertEqual(totals["United Kingdom"], 90.0)  # 50 + 40
        self.assertEqual(totals["Germany"], 150.0)  # 100 + 50
        self.assertEqual(totals["France"], 150.0)

    def test_calculate_customer_lifetime_value(self):
        """Test customer lifetime value calculation."""
        clv = calculate_customer_lifetime_value(self.records)
        self.assertEqual(clv[1001], 90.0)   # 50 + 40
        self.assertEqual(clv[1002], 150.0)  # 100 + 50
        self.assertEqual(clv[1003], 150.0)


class TestEdgeCases(unittest.TestCase):
    """Tests for edge cases."""
    
    def test_empty_list_total_sales(self):
        """Test total sales with empty list."""
        self.assertEqual(calculate_total_sales([]), 0.0)

    def test_empty_list_average_sales(self):
        """Test average sales with empty list."""
        self.assertEqual(calculate_average_sales([]), 0.0)

    def test_empty_list_statistics(self):
        """Test statistics with empty list."""
        stats = calculate_statistics([])
        self.assertEqual(stats['total'], 0.0)
        self.assertEqual(stats['count'], 0)

    def test_empty_list_min_max(self):
        """Test min/max with empty list."""
        min_rec, max_rec = get_min_max_sales([])
        self.assertIsNone(min_rec)
        self.assertIsNone(max_rec)

    def test_single_record(self):
        """Test analysis with single record."""
        records = [SalesRecord(
            "INV001", "A1", "Product", 5, datetime.now(),
            20.0, 1001, "UK", 100.0
        )]
        
        self.assertEqual(calculate_total_sales(records), 100.0)
        self.assertEqual(calculate_average_sales(records), 100.0)
        
        stats = calculate_statistics(records)
        self.assertEqual(stats['min'], 100.0)
        self.assertEqual(stats['max'], 100.0)
        self.assertEqual(stats['median'], 100.0)

    def test_filter_no_matches(self):
        """Test filtering with no matching records."""
        records = [SalesRecord(
            "INV001", "A1", "Product", 5, datetime.now(),
            20.0, 1001, "UK", 100.0
        )]
        filtered = filter_sales_by_country(records, "NonexistentCountry")
        self.assertEqual(len(filtered), 0)

    def test_none_customer_id(self):
        """Test handling of None customer_id."""
        records = [
            SalesRecord("INV001", "A1", "Product", 5, datetime.now(), 20.0, None, "UK", 100.0),
            SalesRecord("INV002", "A1", "Product", 5, datetime.now(), 20.0, 1001, "UK", 100.0),
        ]
        
        # Should not crash and should handle None gracefully
        stats = calculate_statistics(records)
        self.assertEqual(stats['unique_customers'], 1)  # Only count non-None
        
        clv = calculate_customer_lifetime_value(records)
        self.assertEqual(len(clv), 1)  # Only customer 1001


if __name__ == '__main__':
    unittest.main()
