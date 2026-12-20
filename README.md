# Supermarket Management – Odoo 18

An Odoo 18 Community module designed to organize supermarket operations through a unified application menu.

## Overview

Supermarket Management provides a dedicated application menu that brings together important Odoo business operations in one place.

The module also introduces a custom model for managing supermarket categories.

## Current Features

### 1. Products
- View and manage products.
- Access product categories.
- Access Point of Sale product categories.

### 2. Point of Sale
- Open Point of Sale.
- View POS orders.
- Access POS payments.

### 3. Sales
- Manage customers.
- View customer invoices.
- View customer refunds.

### 4. Purchases
- Manage purchase quotations.
- Manage purchase orders.
- Manage vendors.
- View vendor bills and refunds.
- Access vendor payments.

### 5. Inventory
- Manage receipts.
- Manage deliveries.
- Manage internal transfers.
- Access replenishment.
- Manage inventory adjustments.
- View locations and lots.

### 6. Expenses
- Access employee expenses.

### 7. Reports
- POS orders reports.
- Sales details reports.
- Daily sales reports.
- Inventory movement analysis.
- Invoice analysis.

### 8. Custom Supermarket Categories
The module includes a custom model: `supermarket.category`.

Fields:
- `name`: Category name.
- `active`: Active/inactive status.
- `description`: Category description.

## Technical Information

| Property | Value |
|---|---|
| Module Name | my_supermarket |
| Technical Version | 18.0.1.0.0 |
| Odoo Version | 18.0 Community |
| Category | Sales |
| Language | Python, XML |
| Database | PostgreSQL |

## Dependencies

This module depends on the following Odoo modules:

- `base`
- `product`
- `point_of_sale`
- `stock`
- `purchase`
- `account`
- `hr_expense`

## Installation

1. Copy the `my_supermarket` directory into your custom addons directory.
2. Make sure the custom addons directory is included in the Odoo configuration file.
3. Restart the Odoo server.
4. Enable Developer Mode.
5. Update the Apps List.
6. Search for **Supermarket Management**.
7. Install the module.

### Installation Command

```bash
./venv/bin/python odoo/odoo-bin -c odoo.conf -d YOUR_DATABASE -i my_supermarket --stop-after-init
```

Replace `YOUR_DATABASE` with your database name.

## Access Rights

The current security configuration grants internal users the following permissions on supermarket categories:

- Read
- Write
- Create
- Delete

These permissions can be restricted to specific user groups in future versions.

## Development Status

**Status: Initial Development Version**

The module currently provides a unified menu for accessing standard Odoo business applications, along with a custom supermarket category model.

Future development may include:

- Cashier and manager roles.
- Cash register and shift management.
- Barcode-based product operations.
- Low-stock alerts.
- Product price management.
- Supermarket-specific reports.
- License and subscription management.

The module should be tested in a separate database before production deployment.

Always create a database backup before installing updates on a customer database.

## Author

Abdullah Essa

## License

No explicit license has been declared in the current module manifest. Distribution terms must be confirmed before publishing a release.
