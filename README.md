# Intuit Build Challenge

Solutions for the Intuit Build Challenge, demonstrating proficiency in **concurrent programming** and **functional programming** paradigms using Python.

---

## 📁 Project Structure

```
intuit-build-challenge/
├── README.md
├── Task 1/                          # Producer-Consumer Pattern
│   └── src/
│       ├── main/producer_consumer/
│       │   ├── __init__.py
│       │   ├── producer.py          # Producer class with source container
│       │   ├── consumer.py          # Consumer class with destination container
│       │   └── main.py              # Application entry point
│       └── test/producer_consumer/
│           ├── __init__.py
│           └── test_producer_consumer.py
│
└── Task 2/                          # CSV Data Analysis
    └── src/
        ├── main/csv_analysis/
        │   ├── __init__.py
        │   ├── model.py             # Immutable SalesRecord dataclass
        │   ├── parser.py            # CSV parsing with multiple datetime formats
        │   ├── analyzer.py          # 20+ functional analysis functions
        │   └── main.py              # Application entry point
        └── test/
            ├── csv_analysis/
            │   ├── __init__.py
            │   └── test_csv_analysis.py
            └── resources/
                └── Online_Retail.csv    # UCI Online Retail Dataset (541K records)
```

---

## 🚀 Prerequisites

- **Python 3.10+** (tested on Python 3.12)
- No external dependencies required (uses standard library only)

---

## 🛠️ Installation & Setup

It is recommended to use a virtual environment to manage dependencies.

### 1. Create and Activate Virtual Environment

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

### 2. Install Dependencies

```bash
cd intuit-build-challenge
pip install -r requirements.txt
```

---

## Task 1: Producer-Consumer Pattern

### Overview

Implementation of the classic producer-consumer pattern demonstrating:
- **Thread synchronization** using `queue.Queue` (thread-safe blocking queue)
- **Wait/Notify mechanism** via timeout-based blocking and `threading.Event`
- **Source container** → Producer reads items from a source list
- **Destination container** → Consumer stores processed items in a destination list
- **Graceful shutdown** ensuring all items are processed before termination

### Run the Application

```bash
cd intuit-build-challenge
PYTHONPATH="Task 1/src/main" python3 "Task 1/src/main/producer_consumer/main.py"
```

### Run Tests (11 tests)

```bash
cd intuit-build-challenge
PYTHONPATH="Task 1/src/main" python3 "Task 1/src/test/producer_consumer/test_producer_consumer.py"
```

### Sample Output

```
2025-11-26 19:29:49,613 - MainThread - INFO - ============================================================
2025-11-26 19:29:49,613 - MainThread - INFO - Starting Producer-Consumer Application
2025-11-26 19:29:49,613 - MainThread - INFO - ============================================================
2025-11-26 19:29:49,613 - MainThread - INFO - Configuration: 2 producers, 2 consumers
2025-11-26 19:29:49,613 - MainThread - INFO - Queue size: 5, Runtime: 10s
2025-11-26 19:29:49,613 - MainThread - INFO - Source items: 20
2025-11-26 19:29:49,613 - MainThread - INFO - ============================================================
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_0 - INFO - Producer 1 started.
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_0 - INFO - Producer 1 produced: Data-0
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_1 - INFO - Producer 2 started.
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_0 - INFO - Producer 1 produced: Data-1
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_2 - INFO - Consumer 1 started.
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_1 - INFO - Producer 2 produced: Data-10
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_3 - INFO - Consumer 2 started.
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_0 - INFO - Producer 1 produced: Data-2
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_2 - INFO - Consumer 1 consumed: Data-0
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_1 - INFO - Producer 2 produced: Data-11
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_3 - INFO - Consumer 2 consumed: Data-1
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_0 - INFO - Producer 1 produced: Data-3
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_2 - INFO - Consumer 1 consumed: Data-10
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_1 - INFO - Producer 2 produced: Data-12
2025-11-26 19:29:49,613 - ThreadPoolExecutor-0_3 - INFO - Consumer 2 consumed: Data-2
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_0 - INFO - Producer 1 produced: Data-4
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_2 - INFO - Consumer 1 consumed: Data-11
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_1 - INFO - Producer 2 produced: Data-13
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_3 - INFO - Consumer 2 consumed: Data-3
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_0 - INFO - Producer 1 produced: Data-5
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_2 - INFO - Consumer 1 consumed: Data-12
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_1 - INFO - Producer 2 produced: Data-14
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_3 - INFO - Consumer 2 consumed: Data-4
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_0 - INFO - Producer 1 produced: Data-6
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_2 - INFO - Consumer 1 consumed: Data-13
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_1 - INFO - Producer 2 produced: Data-15
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_3 - INFO - Consumer 2 consumed: Data-5
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_0 - INFO - Producer 1 produced: Data-7
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_2 - INFO - Consumer 1 consumed: Data-14
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_1 - INFO - Producer 2 produced: Data-16
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_3 - INFO - Consumer 2 consumed: Data-6
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_0 - INFO - Producer 1 produced: Data-8
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_2 - INFO - Consumer 1 consumed: Data-15
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_1 - INFO - Producer 2 produced: Data-17
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_3 - INFO - Consumer 2 consumed: Data-7
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_0 - INFO - Producer 1 produced: Data-9
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_2 - INFO - Consumer 1 consumed: Data-16
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_1 - INFO - Producer 2 produced: Data-18
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_3 - INFO - Consumer 2 consumed: Data-8
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_0 - INFO - Producer 1 stopped. Total produced: 10
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_2 - INFO - Consumer 1 consumed: Data-17
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_1 - INFO - Producer 2 produced: Data-19
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_3 - INFO - Consumer 2 consumed: Data-9
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_2 - INFO - Consumer 1 consumed: Data-18
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_1 - INFO - Producer 2 stopped. Total produced: 10
2025-11-26 19:29:49,614 - ThreadPoolExecutor-0_3 - INFO - Consumer 2 consumed: Data-19
2025-11-26 19:29:49,715 - MainThread - INFO - Initiating graceful shutdown...
2025-11-26 19:29:50,623 - ThreadPoolExecutor-0_3 - INFO - Consumer 2 stopped. Total consumed: 10
2025-11-26 19:29:50,623 - ThreadPoolExecutor-0_2 - INFO - Consumer 1 stopped. Total consumed: 10
2025-11-26 19:29:50,624 - MainThread - INFO - ============================================================
2025-11-26 19:29:50,624 - MainThread - INFO - Application Summary
2025-11-26 19:29:50,624 - MainThread - INFO - ============================================================
2025-11-26 19:29:50,624 - MainThread - INFO - Source items:      20
2025-11-26 19:29:50,625 - MainThread - INFO - Destination items: 20
2025-11-26 19:29:50,625 - MainThread - INFO - ============================================================
2025-11-26 19:29:50,625 - MainThread - INFO - ✓ All items successfully transferred from source to destination!
2025-11-26 19:29:50,625 - MainThread - INFO - Application finished.
```

### Design Decisions

| Decision | Rationale |
|----------|-----------|
| `queue.Queue` for shared buffer | Thread-safe blocking queue with built-in synchronization |
| `threading.Event` for shutdown | Clean signaling mechanism for graceful termination |
| Timeout-based blocking (1s) | Allows periodic checking of stop_event while blocking |
| Source/Destination containers | Fulfills spec requirement for data transfer between containers |
| `ThreadPoolExecutor` | Clean thread lifecycle management with context manager |
| Thread-safe counters with locks | Accurate tracking of produced/consumed items |

---

## Task 2: CSV Data Analysis (UCI Online Retail Dataset)

### Overview

Data analysis application demonstrating functional programming paradigms:
- **Functional operations**: `reduce`, `filter`, `map`, `groupby`, lambda expressions
- **Immutable data model**: `@dataclass(frozen=True)` for thread-safety
- **Stream-like processing**: Lazy parsing option for large files
- **20+ analytical functions** showcasing various FP patterns

### Dataset Selection Rationale

Selected the **UCI Online Retail Dataset** from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/ml/datasets/online+retail):

| Attribute | Value |
|-----------|-------|
| **Records** | 541,909 transactions (530K after filtering returns) |
| **Time Period** | December 2010 - December 2011 |
| **Source** | UK-based online gift retailer |
| **Countries** | 38 countries (international sales) |
| **Revenue** | £10.6 million total |
| **Customers** | 4,338 unique customers |
| **Products** | 4,015 unique products |

**Why this dataset over Sample-Superstore:**
1. **10x larger** - 541K vs 10K records, demonstrates performance
2. **International scope** - Sales to 38 countries enables geographic analysis
3. **More complex** - Requires handling returns (negative quantities), missing customer IDs
4. **Real-world data** - From UCI ML Repository, widely used in academia
5. **Time granularity** - Timestamps enable hourly/daily analysis
6. **Currency** - GBP (British Pounds) for international business context

### Setup Dataset

Before running the application or tests, download the required dataset:

```bash
cd intuit-build-challenge
python3 "Task 2/utils/download_dataset.py"
```

### Run the Application

```bash
cd intuit-build-challenge
PYTHONPATH="Task 2/src/main" python3 "Task 2/src/main/csv_analysis/main.py"
```

### Run Tests (39 tests)

```bash
cd intuit-build-challenge
PYTHONPATH="Task 2/src/main" python3 "Task 2/src/test/csv_analysis/test_csv_analysis.py"
```

### Sample Output

```
======================================================================
  UCI ONLINE RETAIL DATASET - SALES ANALYSIS REPORT
======================================================================
  Dataset: UK-based online retailer (Dec 2010 - Dec 2011)
  Source:  UCI Machine Learning Repository
======================================================================

======================================================================
  1. Overall Statistics
======================================================================
  Total Revenue:       £10,666,684.54
  Total Transactions:  530,104
  Total Items Sold:    5,588,376
  Average Transaction: £20.12
  Average Order Value: £534.40
  Minimum Sale:        £0.00
  Maximum Sale:        £168,469.60
  Median Sale:         £9.90
  Unique Customers:    4,338
  Unique Products:     4,015

======================================================================
  2. Top 10 Countries by Sales Revenue
======================================================================
   1. United Kingdom            £9,025,222.08 ( 84.6%) ██████████████████████████████████████████
   2. Netherlands               £  285,446.34 (  2.7%) █
   3. EIRE                      £  283,453.96 (  2.7%) █
   4. Germany                   £  228,867.14 (  2.1%) █
   5. France                    £  209,715.11 (  2.0%) 
   6. Australia                 £  138,521.31 (  1.3%) 
   7. Spain                     £   61,577.11 (  0.6%) 
   8. Switzerland               £   57,089.90 (  0.5%) 
   9. Belgium                   £   41,196.34 (  0.4%) 
  10. Sweden                    £   38,378.33 (  0.4%) 

======================================================================
  3. Transaction Distribution by Country
======================================================================
  United Kingdom             485,123 transactions ( 91.5%)
  Germany                      9,040 transactions (  1.7%)
  France                       8,407 transactions (  1.6%)
  EIRE                         7,890 transactions (  1.5%)
  Spain                        2,484 transactions (  0.5%)
  Netherlands                  2,359 transactions (  0.4%)
  Belgium                      2,031 transactions (  0.4%)
  Switzerland                  1,966 transactions (  0.4%)
  Portugal                     1,501 transactions (  0.3%)
  Australia                    1,182 transactions (  0.2%)

======================================================================
  4. Top 10 Products by Revenue
======================================================================
   1. DOTCOM POSTAGE                                £206,248.77
   2. REGENCY CAKESTAND 3 TIER                      £174,484.74
   3. PAPER CRAFT , LITTLE BIRDIE                   £168,469.60
   4. WHITE HANGING HEART T-LIGHT HOLDER            £106,292.77
   5. PARTY BUNTING                                 £ 99,504.33
   6. JUMBO BAG RED RETROSPOT                       £ 94,340.05
   7. MEDIUM CERAMIC TOP STORAGE JAR                £ 81,700.92
   8. Manual                                        £ 78,112.82
   9. POSTAGE                                       £ 78,101.88
  10. RABBIT NIGHT LIGHT                            £ 66,964.99

======================================================================
  5. Top 10 Products by Quantity Sold
======================================================================
   1. PAPER CRAFT , LITTLE BIRDIE                       80,995 units
   2. MEDIUM CERAMIC TOP STORAGE JAR                    78,033 units
   3. WORLD WAR 2 GLIDERS ASSTD DESIGNS                 55,047 units
   4. JUMBO BAG RED RETROSPOT                           48,474 units
   5. WHITE HANGING HEART T-LIGHT HOLDER                37,891 units
   6. POPCORN HOLDER                                    36,761 units
   7. ASSORTED COLOUR BIRD ORNAMENT                     36,461 units
   8. PACK OF 72 RETROSPOT CAKE CASES                   36,419 units
   9. RABBIT NIGHT LIGHT                                30,788 units
  10. MINI PAINT SET VINTAGE                            26,633 units

======================================================================
  6. Top 10 Customers by Total Spend
======================================================================
   1. Customer #14646      £  280,206.02
   2. Customer #18102      £  259,657.30
   3. Customer #17450      £  194,550.79
   4. Customer #16446      £  168,472.50
   5. Customer #14911      £  143,825.06
   6. Customer #12415      £  124,914.53
   7. Customer #14156      £  117,379.63
   8. Customer #17511      £   91,062.38
   9. Customer #16029      £   81,024.84
  10. Customer #12346      £   77,183.60

======================================================================
  7. Extreme Transaction Values
======================================================================
  Smallest Transaction:
    - Product:  PADS TO MATCH ALL CUSHIONS
    - Amount:   £0.00
    - Country:  United Kingdom
    - Date:     2011-04-15 09:27

  Largest Transaction:
    - Product:  PAPER CRAFT , LITTLE BIRDIE
    - Amount:   £168,469.60
    - Country:  United Kingdom
    - Date:     2011-12-09 09:15

======================================================================
  8. Monthly Sales Trend
======================================================================
  2010-12: £  823,746.14 ████████████████
  2011-01: £  691,364.56 █████████████
  2011-02: £  523,631.89 ██████████
  2011-03: £  717,639.36 ██████████████
  2011-04: £  537,808.62 ██████████
  2011-05: £  770,536.02 ███████████████
  2011-06: £  761,739.90 ███████████████
  2011-07: £  719,221.19 ██████████████
  2011-08: £  759,138.38 ███████████████
  2011-09: £1,058,590.17 █████████████████████
  2011-10: £1,154,979.30 ███████████████████████
  2011-11: £1,509,496.33 ██████████████████████████████
  2011-12: £  638,792.68 ████████████

======================================================================
  9. Sales by Day of Week
======================================================================
  Monday     £1,779,575.04 █████████████████
  Tuesday    £2,178,632.61 █████████████████████
  Wednesday  £1,851,147.81 ██████████████████
  Thursday   £2,203,161.24 ██████████████████████
  Friday     £1,840,340.23 ██████████████████
  Sunday     £  813,827.61 ████████

======================================================================
  10. Sales by Hour of Day (Peak Hours Analysis)
======================================================================
  Top 5 busiest hours:
    10:00 - 10:59  £1,446,742.70
    12:00 - 12:59  £1,444,245.88
    15:00 - 15:59  £1,352,972.18
    13:00 - 13:59  £1,265,736.30
    11:00 - 11:59  £1,239,954.44

======================================================================
  11. International Market Analysis (Non-UK)
======================================================================
  International Revenue:    £1,641,462.46 (15.4% of total)
  International Orders:     44,981
  Countries Served:         37
  Avg International Order:  £36.49

  Top 5 International Markets:
    1. Netherlands          £  285,446.34
    2. EIRE                 £  283,453.96
    3. Germany              £  228,867.14
    4. France               £  209,715.11
    5. Australia            £  138,521.31

======================================================================
  12. UK Market Deep Dive
======================================================================
  UK Revenue:           £9,025,222.08 (84.6% of total)
  UK Transactions:      485,123
  UK Customers:         3,920
  Avg UK Transaction:   £18.60

  Top 5 UK Products:
    1. DOTCOM POSTAGE                           £206,248.77
    2. PAPER CRAFT , LITTLE BIRDIE              £168,469.60
    3. REGENCY CAKESTAND 3 TIER                 £142,273.29
    4. WHITE HANGING HEART T-LIGHT HOLDER       £100,497.72
    5. PARTY BUNTING                            £ 93,658.53

======================================================================
  Analysis complete. All amounts in British Pounds (£/GBP).
```

### Analytical Functions (20+)

| Function | Description | FP Concept |
|----------|-------------|------------|
| `calculate_total_sales` | Sum of all sales | `reduce` |
| `calculate_total_quantity` | Total items sold | `reduce` |
| `calculate_average_sales` | Mean transaction value | `reduce` |
| `calculate_statistics` | Comprehensive stats (total, avg, min, max, median, etc.) | Multiple |
| `calculate_average_order_value` | Revenue / unique invoices | `reduce` + `set` |
| `group_sales_by_country` | Group records by country | `groupby` |
| `group_sales_by_month` | Aggregate by year-month | `groupby` + `sum` |
| `group_sales_by_day_of_week` | Sales by weekday | `groupby` |
| `group_sales_by_hour` | Hourly sales pattern | `groupby` |
| `filter_sales_by_country` | Filter by country | `filter` + `lambda` |
| `filter_sales_by_product` | Filter by product keyword | `filter` + `lambda` |
| `filter_sales_by_amount_range` | Filter by amount range | `filter` + `lambda` |
| `filter_sales_by_date_range` | Filter by date range | `filter` |
| `top_n_products_by_sales` | Top N products by revenue | `reduce` + `sorted` |
| `top_n_products_by_quantity` | Top N products by units | `reduce` + `sorted` |
| `top_n_countries_by_sales` | Top N countries | `reduce` + `sorted` |
| `top_n_customers_by_sales` | Top N customers (CLV) | `reduce` + `sorted` |
| `get_min_max_sales` | Extreme transaction values | `min`/`max` + `lambda` |
| `count_by_country` | Transaction counts | `Counter` |
| `calculate_sales_by_country` | Sales totals by country | `reduce` |
| `calculate_customer_lifetime_value` | Total spend per customer | `reduce` |

### Design Decisions

| Decision | Rationale |
|----------|-----------|
| `@dataclass(frozen=True)` | Immutability for thread-safety and FP best practices |
| UTF-8 with latin-1 fallback | Handles various file encodings |
| Multiple datetime format support | Robustness for real-world data |
| `valid_sales_only` filter | Excludes returns (negative quantities) by default |
| Generator-based lazy parsing | Memory efficiency for 500K+ records |
| Pure functions in analyzer | No side effects, easy testing, composable |
| Type hints throughout | Self-documenting code, IDE support |
| Amount pre-calculated | `quantity * unit_price` computed at parse time |

---

## 🧪 Test Coverage

### Task 1 Tests (11 tests)
- ✅ Producer reads from source container
- ✅ Consumer stores to destination container
- ✅ Producer stops when source exhausted
- ✅ Blocking behavior on full queue
- ✅ Blocking behavior on empty queue
- ✅ Graceful shutdown with stop event
- ✅ Consumer drains queue before stopping
- ✅ Data integrity (source → destination)
- ✅ Multiple producers and consumers
- ✅ Throughput consistency

### Task 2 Tests (39 tests)
- ✅ SalesRecord model creation and immutability
- ✅ `is_valid_sale` property for return detection
- ✅ Datetime parsing (4 formats)
- ✅ CSV parsing with calculated amounts
- ✅ All 20+ analytical functions
- ✅ Edge cases (empty data, single record)
- ✅ Filtering with no matches
- ✅ Handling of None customer_id
- ✅ Customer lifetime value calculation

---

## 📋 Assumptions

### Task 1
1. Items in source container are processed in order (FIFO within each producer)
2. Multiple consumers share a single destination (thread-safe with locks)
3. Producer stops when source is exhausted OR stop_event is set
4. Consumer drains remaining queue items after stop signal

### Task 2
1. CSV has UCI Online Retail format: `InvoiceNo`, `StockCode`, `Description`, `Quantity`, `InvoiceDate`, `UnitPrice`, `CustomerID`, `Country`
2. Amounts are calculated as `Quantity × UnitPrice`
3. Returns (negative quantities) and invalid transactions are filtered by default
4. CustomerID may be missing (None) for some transactions
5. All monetary values are in British Pounds (GBP)
6. Dates support multiple formats: `YYYY-MM-DD HH:MM:SS`, `M/D/YYYY H:MM`, `YYYY-MM-DD`

---

## 📊 Performance

| Metric | Task 1 | Task 2 |
|--------|--------|--------|
| Records Processed | 20 (configurable) | 530,104 |
| Processing Time | < 1 second | ~3 seconds |
| Memory Usage | Minimal | ~200MB for full dataset |
| Test Execution | ~10 seconds | < 1 second |

---

## 👤 Author

Abhinav Prakash

---

## 📄 License

This project is submitted as part of the Intuit Build Challenge.
