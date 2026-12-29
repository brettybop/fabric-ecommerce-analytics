# Olist source data dictionary

[Source relationships](source_erd.md) · [Quality rules](data_quality_rules.md)

[Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) · Historical CSV snapshot · 9 files · 1,550,922 rows

Local Pandas results establish the observed keys and null counts. CSV headers are preserved below. Types are proposed Silver targets. Validate formats before casting. Use decimal(18,2) for BRL and five-character text for ZIP prefixes.

| File | Rows | Grain | Observed candidate key |
|---|---:|---|---|
| olist_orders_dataset.csv | 99,441 | Order | order_id |
| olist_customers_dataset.csv | 99,441 | Customer record associated with an order | customer_id |
| olist_order_items_dataset.csv | 112,650 | Item in an order | order_id, order_item_id |
| olist_order_payments_dataset.csv | 103,886 | Payment sequence in an order | order_id, payment_sequential |
| olist_products_dataset.csv | 32,951 | Product | product_id |
| olist_sellers_dataset.csv | 3,095 | Seller | seller_id |
| olist_order_reviews_dataset.csv | 99,224 | Review–order association | review_id, order_id |
| olist_geolocation_dataset.csv | 1,000,163 | Geographic observation, repeats allowed | None established |
| product_category_name_translation.csv | 71 | Category mapping | product_category_name |

## Fields

Null counts are per field within each group. Zero observed nulls describes this snapshot only.

| Source | Fields | Target type | Nulls each | Meaning |
|---|---|---|---:|---|
| Orders | order_id, customer_id | Text | 0 | Order and linked customer record |
| Orders | order_status | Text | 0 | Status at extraction |
| Orders | order_purchase_timestamp, order_estimated_delivery_date | Timestamp | 0 | Placement and promised delivery |
| Orders | order_approved_at | Timestamp | 160 | Approval |
| Orders | order_delivered_carrier_date | Timestamp | 1,783 | Handoff to carrier |
| Orders | order_delivered_customer_date | Timestamp | 2,965 | Customer delivery |
| Customers | customer_id, customer_unique_id | Text | 0 | Order-specific record and persistent identity (96,096 distinct identities) |
| Customers | customer_zip_code_prefix, customer_city, customer_state | Text | 0 | Order-associated customer location |
| Items | order_id, product_id, seller_id | Text | 0 | Parent order, item product and seller |
| Items | order_item_id | Integer | 0 | Within-order item sequence |
| Items | shipping_limit_date | Timestamp | 0 | Shipping deadline |
| Items | price, freight_value | Decimal | 0 | Item price and allocated freight in BRL |
| Payments | order_id, payment_type | Text | 0 | Order and recorded payment method |
| Payments | payment_sequential, payment_installments | Integer | 0 | Sequence number and installment count |
| Payments | payment_value | Decimal | 0 | Amount recorded for this payment in BRL |
| Products | product_id | Text | 0 | Product identifier |
| Products | product_category_name | Text | 610 | Original category label |
| Products | product_name_lenght, product_description_lenght, product_photos_qty | Integer | 610 | Name length, description length and photo count. Correct spelling in Silver. |
| Products | product_weight_g, product_length_cm, product_height_cm, product_width_cm | Numeric | 2 | Weight in grams and dimensions in centimeters |
| Sellers | seller_id | Text | 0 | Seller identifier |
| Sellers | seller_zip_code_prefix, seller_city, seller_state | Text | 0 | Seller location |
| Reviews | review_id, order_id | Text | 0 | Review and linked order identifiers |
| Reviews | review_score | Integer | 0 | Submitted rating |
| Reviews | review_comment_title | Text | 87,656 | Optional title |
| Reviews | review_comment_message | Text | 58,247 | Optional written feedback |
| Reviews | review_creation_date, review_answer_timestamp | Timestamp | 0 | Creation and response times |
| Geolocation | geolocation_zip_code_prefix, geolocation_city, geolocation_state | Text | 0 | Postal prefix and locality |
| Geolocation | geolocation_lat, geolocation_lng | Double | 0 | Latitude and longitude |
| Translation | product_category_name, product_category_name_english | Text | 0 | Original and English labels |

Geolocation contains 19,015 distinct prefixes and 261,831 exact duplicate occurrences beyond first rows. Removing exact duplicates alone still leaves 738,332 observations.
