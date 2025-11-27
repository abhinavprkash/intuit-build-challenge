import logging
import sys
from typing import List

from csv_analysis.parser import parse_csv
from csv_analysis.model import SalesRecord, SalesRecords
from csv_analysis.analyzer import (
    calculate_total_sales,
    calculate_total_quantity,
    calculate_average_sales,
    calculate_statistics,
    calculate_average_order_value,
    group_sales_by_country,
    group_sales_by_month,
    group_sales_by_day_of_week,
    group_sales_by_hour,
    filter_sales_by_country,
    top_n_products_by_sales,
    top_n_products_by_quantity,
    top_n_countries_by_sales,
    top_n_customers_by_sales,
    get_min_max_sales,
    count_by_country,
    calculate_sales_by_country,
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def print_separator(title: str = "") -> None:
    """Print a formatted section separator."""
    print("\n" + "=" * 70)
    if title:
        print(f"  {title}")
        print("=" * 70)


def analyze_and_display(records: SalesRecords) -> None:
    """
    Perform comprehensive analysis and display results.
    """
    print_separator("UCI ONLINE RETAIL DATASET - SALES ANALYSIS REPORT")
    print("  Dataset: UK-based online retailer (Dec 2010 - Dec 2011)")
    print("  Source:  UCI Machine Learning Repository")
    print("=" * 70)
    
    # 1. Overall Statistics
    print_separator("1. Overall Statistics")
    stats = calculate_statistics(records)
    avg_order_value = calculate_average_order_value(records)
    
    print(f"  Total Revenue:       £{stats['total']:,.2f}")
    print(f"  Total Transactions:  {int(stats['count']):,}")
    print(f"  Total Items Sold:    {int(stats['total_quantity']):,}")
    print(f"  Average Transaction: £{stats['average']:,.2f}")
    print(f"  Average Order Value: £{avg_order_value:,.2f}")
    print(f"  Minimum Sale:        £{stats['min']:,.2f}")
    print(f"  Maximum Sale:        £{stats['max']:,.2f}")
    print(f"  Median Sale:         £{stats['median']:,.2f}")
    print(f"  Unique Customers:    {int(stats['unique_customers']):,}")
    print(f"  Unique Products:     {int(stats['unique_products']):,}")

    # 2. Top 10 Countries by Sales
    print_separator("2. Top 10 Countries by Sales Revenue")
    top_countries = top_n_countries_by_sales(records, n=10)
    total_sales = stats['total']
    for i, (country, sales) in enumerate(top_countries, 1):
        percentage = (sales / total_sales) * 100
        bar = "█" * int(percentage / 2)
        print(f"  {i:2}. {country:<25} £{sales:>12,.2f} ({percentage:5.1f}%) {bar}")

    # 3. Sales by Country (Transaction Count)
    print_separator("3. Transaction Distribution by Country")
    country_counts = count_by_country(records)
    sorted_counts = sorted(country_counts.items(), key=lambda x: x[1], reverse=True)[:10]
    for country, count in sorted_counts:
        percentage = (count / stats['count']) * 100
        print(f"  {country:<25} {count:>8,} transactions ({percentage:5.1f}%)")

    # 4. Top 10 Products by Revenue
    print_separator("4. Top 10 Products by Revenue")
    top_products = top_n_products_by_sales(records, n=10)
    for i, (product, sales) in enumerate(top_products, 1):
        print(f"  {i:2}. {product[:45]:<45} £{sales:>10,.2f}")

    # 5. Top 10 Products by Quantity
    print_separator("5. Top 10 Products by Quantity Sold")
    top_qty_products = top_n_products_by_quantity(records, n=10)
    for i, (product, qty) in enumerate(top_qty_products, 1):
        print(f"  {i:2}. {product[:45]:<45} {qty:>10,} units")

    # 6. Top 10 Customers by Lifetime Value
    print_separator("6. Top 10 Customers by Total Spend")
    top_customers = top_n_customers_by_sales(records, n=10)
    for i, (customer_id, sales) in enumerate(top_customers, 1):
        print(f"  {i:2}. Customer #{customer_id:<10} £{sales:>12,.2f}")

    # 7. Extreme Values
    print_separator("7. Extreme Transaction Values")
    min_record, max_record = get_min_max_sales(records)
    if min_record and max_record:
        print(f"  Smallest Transaction:")
        print(f"    - Product:  {min_record.product[:50]}")
        print(f"    - Amount:   £{min_record.amount:.2f}")
        print(f"    - Country:  {min_record.country}")
        print(f"    - Date:     {min_record.invoice_date.strftime('%Y-%m-%d %H:%M')}")
        print()
        print(f"  Largest Transaction:")
        print(f"    - Product:  {max_record.product[:50]}")
        print(f"    - Amount:   £{max_record.amount:,.2f}")
        print(f"    - Country:  {max_record.country}")
        print(f"    - Date:     {max_record.invoice_date.strftime('%Y-%m-%d %H:%M')}")

    # 8. Monthly Sales Trend
    print_separator("8. Monthly Sales Trend")
    monthly_sales = group_sales_by_month(records)
    for month, sales in sorted(monthly_sales.items()):
        bar = "█" * int(sales / 50000)  # Scale for visualization
        print(f"  {month}: £{sales:>12,.2f} {bar}")

    # 9. Sales by Day of Week
    print_separator("9. Sales by Day of Week")
    daily_sales = group_sales_by_day_of_week(records)
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    for day in day_order:
        if day in daily_sales:
            sales = daily_sales[day]
            bar = "█" * int(sales / 100000)
            print(f"  {day:<10} £{sales:>12,.2f} {bar}")

    # 10. Sales by Hour
    print_separator("10. Sales by Hour of Day (Peak Hours Analysis)")
    hourly_sales = group_sales_by_hour(records)
    sorted_hours = sorted(hourly_sales.items(), key=lambda x: x[1], reverse=True)[:5]
    print("  Top 5 busiest hours:")
    for hour, sales in sorted_hours:
        print(f"    {hour:02d}:00 - {hour:02d}:59  £{sales:>12,.2f}")

    # 11. Non-UK Market Analysis
    print_separator("11. International Market Analysis (Non-UK)")
    non_uk_records = list(filter(lambda r: r.country != 'United Kingdom', records))
    non_uk_stats = calculate_statistics(non_uk_records)
    non_uk_percentage = (non_uk_stats['total'] / total_sales) * 100
    
    print(f"  International Revenue:    £{non_uk_stats['total']:,.2f} ({non_uk_percentage:.1f}% of total)")
    print(f"  International Orders:     {int(non_uk_stats['count']):,}")
    print(f"  Countries Served:         {len(set(r.country for r in non_uk_records))}")
    print(f"  Avg International Order:  £{non_uk_stats['average']:,.2f}")
    
    print("\n  Top 5 International Markets:")
    intl_countries = top_n_countries_by_sales(non_uk_records, n=5)
    for i, (country, sales) in enumerate(intl_countries, 1):
        print(f"    {i}. {country:<20} £{sales:>12,.2f}")

    # 12. UK Deep Dive
    print_separator("12. UK Market Deep Dive")
    uk_records = filter_sales_by_country(records, "United Kingdom")
    uk_stats = calculate_statistics(uk_records)
    uk_percentage = (uk_stats['total'] / total_sales) * 100
    
    print(f"  UK Revenue:           £{uk_stats['total']:,.2f} ({uk_percentage:.1f}% of total)")
    print(f"  UK Transactions:      {int(uk_stats['count']):,}")
    print(f"  UK Customers:         {int(uk_stats['unique_customers']):,}")
    print(f"  Avg UK Transaction:   £{uk_stats['average']:,.2f}")
    
    print("\n  Top 5 UK Products:")
    uk_top_products = top_n_products_by_sales(uk_records, n=5)
    for i, (product, sales) in enumerate(uk_top_products, 1):
        print(f"    {i}. {product[:40]:<40} £{sales:>10,.2f}")

    print_separator()
    print("  Analysis complete. All amounts in British Pounds (£/GBP).")
    print()


def main():
    """
    Main function to run the CSV analysis.
    """
    # Determine file path from command line or use default
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        # Default to the Online Retail dataset
        file_path = "Task 2/src/test/resources/Online_Retail.csv"
    
    logger.info(f"Analyzing data from: {file_path}")
    logger.info("This may take a moment for large datasets...")
    
    records = parse_csv(file_path, valid_sales_only=True)
    
    if not records:
        logger.warning("No valid records found in the file.")
        return
    
    analyze_and_display(records)


if __name__ == "__main__":
    main()
