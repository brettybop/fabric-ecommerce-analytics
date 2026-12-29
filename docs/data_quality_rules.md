# Olist data quality rules

[Data dictionary](source_data_dictionary.md) · [Source relationships](source_erd.md)

The baseline comes from local Pandas profiling of the historical CSVs. The following controls are proposed for Fabric and dbt. Counts apply to this snapshot only.

## Publication checks

| Stage | Proposed rule | Response |
|---|---|---|
| Bronze | Preserve original files. Record batch, file identity, load time and parsed row count. Compare with the source inventory for this backfill. | Stop promotion on missing files or unexplained row differences. |
| Silver | Reject invalid casts of required fields. Check candidate keys in the dictionary for nulls and duplicate combinations. | Retain raw records and isolate violations before publishing. |
| Silver | Verify orders reference customers, items reference products and sellers, and items, payments and reviews reference orders. | Investigate any orphan before publishing. Baseline zero. |
| Silver | Parse timestamps and flag impossible event order. Allow missing dates for stages never reached. | Flag delivered orders missing approval (14), carrier (2) or customer delivery (8). Counts can overlap. Review 6 canceled orders with delivery dates. |
| Silver | Check category and ZIP lookup coverage separately from nulls. | Keep unresolved rows and flag missing matches. |
| Gold | Verify one row per order after joining each aggregate. Reconcile counts and sums to child sources independently. | Block publication on duplicated orders, missing orders or inflation. |
| Gold | Compare item charges and payments by order. | Report missing sides and differences separately. Keep source amounts unchanged. |

## Coverage baselines

- Of 775 orders without items, 603 were unavailable, 164 canceled, 5 created, 2 invoiced and 1 shipped. Flag the invoiced and shipped cases. The single order without payment was delivered.
- Preserve absent review text. A missing comment does not invalidate a score. Test the score domain separately. Five distinct values alone do not establish the range.
- Products have 610 absent categories and 13 populated but untranslated categories across two labels. Retain original labels. Flag unmatched translations separately.
- For geography, 278 of 99,441 customer records and 7 of 3,095 seller records lack a matching normalized prefix. All three prefix columns had zero observed nulls. Use a left join to a unique lookup and retain source city and state. Flag conflicting locations before selecting representative coordinates.

## Financial reconciliation in BRL

Aggregate price plus freight and payment value independently by order. Subtract payment total from item charges. Use fixed-precision decimals in the warehouse and compare with the local two-decimal results. Do not multiply payments by installment count.

| Outcome | Orders | Absolute difference (BRL) |
|---|---:|---:|
| Missing items or payments | 776 | Unknown |
| Exact match at cent precision | 98,089 | 0.00 |
| 0.01–0.05 | 316 | 3.67 |
| 0.06–1.00 | 11 | 5.95 |
| 1.01–10.00 | 151 | 755.17 |
| Above 10.00 | 98 | 2,507.16 |

All 99,441 orders are accounted for. The 576 mismatches total BRL 3,271.95 in absolute differences and −2,870.39 signed. The cause remains unknown. BRL 0.05 is an exploratory reporting threshold only. Keep exact matches distinct from all exceptions.
