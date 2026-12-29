# Olist source relationships

[Data dictionary](source_data_dictionary.md) · [Quality rules](data_quality_rules.md)

Cardinalities describe the profiled CSV snapshot. Each edge names the join column. The dotted edge allows missing category matches.

```mermaiderDiagram
    CUSTOMERS ||--|| ORDERS : customer_id
    ORDERS ||--o{ ORDER_ITEMS : order_id
    ORDERS ||--o{ PAYMENTS : order_id
    ORDERS ||--o{ REVIEWS : order_id
    PRODUCTS ||--|{ ORDER_ITEMS : product_id
    SELLERS ||--|{ ORDER_ITEMS : seller_id
    CATEGORY_TRANSLATION |o..o{ PRODUCTS : product_category_name
```

## Join decisions

- Each customer record matches one order. Group by customer_unique_id to track repeat customers.
- Every item, payment and review matched an order. Respectively 775, 1 and 768 orders lack those children. Preserve all orders using left joins.
- For order reporting, aggregate each child separately to order_id before joining. Keep review count and score sum for a review-weighted average. Directly joining three item rows to two payments would yield six rows before any reviews.
- Review IDs can span orders and orders can have multiple reviews. The pair (review_id, order_id) uniquely identifies all 99,224 associations. Counting rows counts associations.

## Proposed geographic enrichment

Raw Geolocation has multiple observations per prefix. The lookup below is a planned Silver transformation. It must pass uniqueness checks before use.

```mermaid
flowchart TD
    G[Geolocation observations] --> L[One row per normalized ZIP prefix]
    L -->|Optional match| C[Customer records]
    L -->|Optional match| S[Seller records]
```

Normalize all three prefixes to five-character text. Keep the customer and seller rows when coordinates are unavailable. Confirm row counts stay at 99,441 and 3,095 after enrichment.
