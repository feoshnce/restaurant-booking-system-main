# Restaurant Booking System

End-to-end restaurant booking and order management system — MySQL schema design, Python-based stored procedure integration, and Tableau analytics dashboards.

This project implements a complete database engineering pipeline for a restaurant booking and ordering platform. It includes a normalized MySQL database schema with an accompanying ER diagram, five stored procedures for managing bookings, a Python client that connects to the database and demonstrates each procedure, and a Tableau workbook with multiple worksheets and a dashboard built from the order data.

## Project structure

```
├── database/
│   ├── restaurant_booking_schema.sql   # Full schema + all 5 stored procedures
│   └── diagram/
│       └── er_diagram.png              # ER diagram showing table relationships
│
├── python/
│   ├── db_connector.py                 # Connects to MySQL and calls all 5 stored procedures
│   └── output/
│       └── output.txt                  # Captured console output from a successful run
│
├── tableau/
│   ├── little_lemon_reports.twb        # Tableau workbook (data source + worksheets + dashboard)
│   └── docs/
│       ├── dashboard.pdf
│       ├── orders_and_revenue_over_time.pdf
│       ├── popular_cuisine.pdf
│       ├── sales_by_city.pdf
│       └── sales_by_country.pdf
│
└── README.md
```

## Database schema

The database is normalized into 7 tables:

| Table | Purpose |
|---|---|
| `customers` | Customer contact and location details |
| `staff` | Restaurant staff records |
| `bookings` | Table reservations, linked to a customer and a staff member |
| `menu` | Menu entries by course and cuisine |
| `menuitems` | Individual items (starters, desserts, drinks, sides) linked to a menu |
| `orders` | Customer orders, linked to a customer, a menu, and optionally a booking |
| `orderdeliverystatus` | Delivery date and status for each order |

See `database/diagram/er_diagram.png` for the full entity-relationship diagram, and `database/restaurant_booking_schema.sql` for the complete `CREATE TABLE` statements with primary/foreign key constraints.

## Stored procedures

All five required procedures are defined in `database/restaurant_booking_schema.sql`:

| Procedure | Description |
|---|---|
| `GetMaxQuantity()` | Returns the highest quantity ordered across all orders |
| `AddBooking(BookingDate, TableNumber, CustomerID, StaffID)` | Inserts a new booking and returns its generated `BookingID` |
| `UpdateBooking(BookingID, BookingDate, TableNumber)` | Updates the date/table for an existing booking |
| `CancelBooking(BookingID)` | Deletes a booking |
| `ManageBooking(BookingDate, TableNumber, CustomerID, StaffID)` | Checks whether a table is already booked for a given date before inserting — returns a status message either way |

## Python client

`python/db_connector.py` connects to the MySQL database using `mysql-connector-python` and calls each of the five stored procedures in sequence, printing the result of each call. It demonstrates:

- A live connection to the database from an external application.
- `ManageBooking()` reacting differently depending on existing data — the first call confirms a new booking, and an identical second call correctly detects the conflict and rejects it.

**To run it:**

1. Install the dependency:
   ```
   pip install mysql-connector-python
   ```
2. Open `db_connector.py` and set your own MySQL password in `DB_CONFIG`.
3. Run:
   ```
   python db_connector.py
   ```

A captured run is included at `python/output/output.txt`, showing all five procedures executing successfully — including `AddBooking` returning a new `BookingID`, `ManageBooking` confirming a booking and then correctly rejecting a duplicate, and `CancelBooking` removing the record.

## Tableau analysis

`tableau/little_lemon_reports.twb` connects to the same MySQL database (`orders`, `customers`, `menu`, `menuitems`, and `orderdeliverystatus`, related via their foreign keys) and includes the following worksheets, combined into a single dashboard:

- **Sales by Country** — total sales grouped by customer country
- **Sales by City** — total sales grouped by customer city
- **Orders & Revenue Over Time** — order volume and total revenue trended by month
- **Popular Cuisine** — order count broken down by cuisine

Static exports of each worksheet and the combined dashboard are available as PDFs in `tableau/docs/` for quick viewing without opening Tableau.

## Data source

The underlying order data was provided as an Excel file (~21,000 order records) covering customer details, order/delivery dates, quantities, costs, and menu items. It was cleaned (delimiter, date format, and decimal separator corrections) and loaded into a MySQL staging table before being normalized into the schema described above.

## Notes

- Per-item menu prices were not present in the source dataset (only order-level cost/sales totals). Estimated flat prices were assigned by item type (Starter, Dessert, Drink, Side) for demonstration purposes.
- Sample `staff` and `bookings` records were added manually for testing, since the source dataset did not include staff or reservation data.