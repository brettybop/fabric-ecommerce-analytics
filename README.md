# E-Commerce Analytics Platform | Microsoft Fabric

An end-to-end data engineering and analytics project using Microsoft Fabric
and the Brazilian E-Commerce Public Dataset by Olist.

## Project Overview

This project demonstrates the design and development of a modern
lakehouse analytics platform that transforms raw transactional data
into reliable, business-ready analytical datasets.

The project follows a Medallion Architecture and emphasizes data quality,
reproducibility, dimensional modeling, and business intelligence.

## Business Objectives

The platform aims to support analysis of:

- Revenue and sales performance
- Customer purchasing behavior
- Product and category performance
- Seller performance
- Order fulfillment and delivery efficiency
- Customer satisfaction and review scores
- Geographic sales distribution

## Technology Stack

| Technology | Purpose |
|---|---|
| Microsoft Fabric | Integrated data and analytics platform |
| OneLake | Centralized data storage |
| Fabric Lakehouse | Data storage and processing |
| Data Factory | Data ingestion and orchestration |
| Python | Source profiling and analysis |
| PySpark | Data transformation and processing |
| SQL | Data validation and analytical queries |
| Delta Lake | Transactional lakehouse tables |
| Power BI | Semantic modeling and visualization |
| Git and GitHub | Version control and collaboration |
| VS Code | Local development environment |

## Source Data

The project uses the Brazilian E-Commerce Public Dataset by Olist,
containing approximately 100,000 orders placed between 2016 and 2018.

[View the source dataset on Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

### Source Tables

| Dataset | Description |
|---|---|
| Customers | Customer identifiers and locations |
| Orders | Order lifecycle and timestamps |
| Order Items | Individual order line items |
| Order Payments | Payment methods and transaction values |
| Order Reviews | Customer feedback and satisfaction |
| Products | Product attributes and classifications |
| Sellers | Seller identifiers and locations |
| Geolocation | Geographic coordinates and postal codes |
| Category Translation | Product category translations |

Raw source datasets are excluded from version control.

## Planned Architecture

The platform follows a three-layer Medallion Architecture.

| Layer | Purpose |
|---|---|
| Bronze | Raw source ingestion and preservation |
| Silver | Data cleansing, standardization, and validation |
| Gold | Business-ready dimensional models and analytical tables |

![Project Architecture](architecture/mermaid-diagram.png)

## Repository Structure

| Directory | Description |
|---|---|
| architecture/ | Architecture diagrams and source inventory |
| data/ | Local source datasets, excluded from Git |
| docs/ | Technical documentation and data definitions |
| exploration/ | Source profiling and exploratory analysis |
| fabric/ | Microsoft Fabric implementation artifacts |
| powerbi/ | Semantic models and reporting |
| sql/ | SQL transformations and validation queries |
| tests/ | Data quality and integrity tests |

## Technical Documentation

- [Source Data Dictionary](docs/source_data_dictionary.md)
- [Source Entity Relationship Diagram](docs/source_erd.md)
- [Data Quality Rules](docs/data_quality_rules.md)

## Project Roadmap

- [x] Source data acquisition
- [x] Source data profiling
- [x] Initial primary key analysis
- [x] Source data dictionary
- [x] Source relationship documentation
- [x] Initial data quality rules
- [x] Git and GitHub configuration
- [ ] Microsoft Fabric environment configuration
- [ ] Bronze layer ingestion
- [ ] Silver layer transformations
- [ ] Gold layer dimensional modeling
- [ ] Automated data quality validation
- [ ] Pipeline orchestration
- [ ] Power BI semantic modeling
- [ ] Dashboard development
- [ ] Final documentation and reproducibility testing

## Project Status

**In Development**

The source profiling and initial documentation phase is complete.
Implementation of the Microsoft Fabric lakehouse architecture is planned.

## Author

Brett Johnson

[GitHub](https://github.com/brettybop)