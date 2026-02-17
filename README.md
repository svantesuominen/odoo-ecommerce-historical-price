# eCommerce Historical Price Display

This module adds functionality to track and display the lowest price within the previous 30 days on the Odoo eCommerce product page, helping you stay compliant with price transparency regulations (like the EU Omnibus Directive).

## Features

- **Automatic Price Tracking**: Every change to the product's list price is automatically recorded.
- **30-Day Lowest Price**: Automatically computes and displays the lowest price from the last 30 days.
- **Clean UI**: Integrated seamlessly into the website's product price section.
- **Finnish Localization**: Displays "30 päivän alin hinta:" as standard (customizable).
- **Backend Visibility**: The lowest 30-day price is also visible on the product template form under the Sales tab.

## Installation

1. Add the module to your Odoo addons path.
2. Update the Apps list.
3. Install `ecommerce_historical_price`.
4. Upon installation, a post-init hook will record the current price for all existing products to provide immediate historical data.

## Technical Details

- **Model**: `product.price.history` used for storing time-stamped price points.
- **Computed Field**: `lowest_price_30_days` added to `product.template`.
- **Logic**: The lowest price is determined by checking all recorded history within the last 30 days. If the current price is the lowest, it displays that as the reference.
- **Assets**: Custom CSS for premium styling on the frontend.

## Configuration

The display on the frontend is currently set to show when the 30-day lowest price is lower than the current list price. You can modify this behavior by editing `views/website_sale_templates.xml`.

---
Author: Antigravity / Svante
License: LGPL-3
Version: 19.0.1.0.0
