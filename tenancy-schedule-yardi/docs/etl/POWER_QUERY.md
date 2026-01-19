# Power Query Documentation - Tenancy Schedule (État Locatif)

> **[Version Française](POWER_QUERY_FR.md)** | English Version

This document describes the Power Query (M) ETL pipeline architecture and query organization.

---

## Table of Contents

1. [Overview](#1-overview)
2. [Architecture](#2-architecture)
3. [Query Groups](#3-query-groups)
4. [Staging Queries](#4-staging-queries)
5. [Transform Queries](#5-transform-queries)
6. [Parameter Tables](#6-parameter-tables)
7. [Error Checking](#7-error-checking)
8. [Data Flow](#8-data-flow)
9. [Best Practices](#9-best-practices)

---

## 1. Overview

The Power Query pipeline transforms raw data from Microsoft Fabric Dataflows into a structured star schema model for the Tenancy Schedule (État Locatif) report.

### Key Characteristics

| Aspect | Description |
|--------|-------------|
| **Source** | Microsoft Fabric Dataflow (Yardi data) |
| **Target** | Power BI Semantic Model |
| **Currency** | All amounts converted to EUR |
| **Date Handling** | US locale (en-US) for date parsing |

---

## 2. Architecture

### ETL Flow

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Fabric        │     │    Power Query  │     │   Semantic      │
│   Dataflow      │ ──► │    Transform    │ ──► │   Model         │
│   (stg_*)       │     │    (trf_*)      │     │   (Fact_/Ref_)  │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

### Layer Description

| Layer | Prefix | Purpose |
|-------|--------|---------|
| **Staging** | `stg_` | Raw data from Dataflow, no transformations |
| **Transform** | `trf_` | Business logic, cleaning, enrichment |
| **Load** | `Fact_`, `Ref_` | Final tables loaded into the model |

---

## 3. Query Groups

### 3.1 Staging

| Group | Description |
|-------|-------------|
| `Staging\Yardi files` | Raw Yardi data tables |
| `Staging\Other files` | Reference data (countries, lease types, ICG) |

### 3.2 Transform

| Group | Description |
|-------|-------------|
| `Transform\0-Assets has area for lease` | Asset list and unit enhancement |
| `Transform\1-Split properties into assets and legal entities` | Property/Entity dimension creation |
| `Transform\3-Create lease table and its attributes` | Lease dimension and vacancy |
| `Transform\4-Enhance charge schedule` | Charge schedule processing (main pipeline) |
| `Transform\05-Other queries` | Options, guarantees, deposits |

### 3.3 Parameters

| Group | Description |
|-------|-------------|
| `Parameters_sources\sources` | Dataflow connection |
| `Parameters_sources\parameters` | Test mode flags, mapping tables |
| `Parameters_sources\functions` | Reusable M functions |

### 3.4 Load

| Group | Description |
|-------|-------------|
| `Load\Fact tables` | Fact tables for the model |
| `Load\Dimension tables` | Reference/Dimension tables |
| `Load\Error checks` | Data quality validation |

---

## 4. Staging Queries

All staging queries load data directly from Fabric Dataflow with minimal transformation.

### 4.1 Yardi Sources

| Query | Description | Key Columns |
|-------|-------------|-------------|
| `stg_CommProperties` | Commercial properties | Property_Code, Country, Owner |
| `stg_CommLeases` | Commercial leases | Lease_Code, Tenant, Dates |
| `stg_CommChargeSchedules` | Charge schedules | Amounts, Dates, Charge codes |
| `stg_CommUnits` | Commercial units | Unit_Code, Floor, Rental_Type |
| `stg_CommUnitXrefs` | Unit-Lease links | Property, Lease, Unit codes |
| `stg_CommOptions` | Lease options | Option type, Expiration dates |
| `stg_CommSQFTs` | Square footages | Property, Unit, Area |
| `stg_CommCPIIndexDetails` | CPI index values | Index code, Monthly values |
| `stg_CommBankGuarantees` | Bank guarantees | Amount, Issuing bank |
| `stg_EuroCommLeaseDeposits` | Security deposits | Deposit amounts, dates |
| `stg_IntCurrencyExchangeRates` | FX rates | Currency, Rate, Date |
| `stg_CommonChargeCodes` | Charge code reference | Code, Description, Type |
| `stg_CommPropAttributes` | Property attributes | Fund, Level, Asset Class |

### 4.2 Reference Sources

| Query | Description |
|-------|-------------|
| `stg_countries_codes` | ISO country codes |
| `stg_Lease_Types` | Lease type classifications |
| `stg_ICG` | Tenant activity codes |

---

## 5. Transform Queries

### 5.1 Asset & Entity Pipeline

```
stg_CommSQFTs ──► trf_Asset_List ──► trf_Assets
                                          │
stg_CommProperties ──► trf_CommProperties ─┤
                                          │
stg_CommPropAttributes ──► trf_PropAttributes ──► trf_Entities
```

| Query | Purpose | Output |
|-------|---------|--------|
| `trf_Asset_List` | Extract unique asset codes | List of Asset Codes |
| `trf_PropAttributes` | Pivot property attributes | Fund, Level, Asset Class per property |
| `trf_CommProperties` | Clean and map property codes | Standardized property data |
| `trf_Assets` | Create asset dimension | Asset with address, country, class |
| `trf_Entities` | Create legal entity dimension | Entity codes and Fund |

### 5.2 Unit Pipeline

```
stg_CommUnits ──► trf_Units ──► trf_Units_enhanced
```

| Query | Purpose | Output |
|-------|---------|--------|
| `trf_Units` | Clean units, add Prop_Unit_Code | Unit with composite key |
| `trf_Units_enhanced` | Normalize parking codes | Enhanced unit codes |

### 5.3 Lease Pipeline

```
stg_CommLeases ──► trf_Leases ◄── trf_Lease_Vacancy_attributes
                       │
stg_CommUnitXrefs ──► trf_UnitsXrefLeases
```

| Query | Purpose | Output |
|-------|---------|--------|
| `trf_Leases` | Master lease transformation | Leases with amendments + vacancies |
| `trf_Lease_Vacancy_attributes` | Create vacancy records | Placeholder lease records |
| `trf_UnitsXrefLeases` | Unit-lease associations | Start/End dates per unit |
| `trf_Asset_Vacancy_attributes` | Vacancy ItemIds | Vacancy keys for units |

### 5.4 Charge Schedule Pipeline (Main)

```
stg_CommChargeSchedules ──► trf_ChargeSchedule ──► trf_ChargeSchedule_Charges
                                │
stg_CommonChargeCodes ──► trf_ChargeCodes
                                │
                                ▼
                    trf_Charges_All_Units ──► trf_Charges_with_areas_amounts
                                │
                                ▼
                    trf_Charges_with_Amount_local_cur ──► Final Fact Tables
```

| Query | Purpose | Output |
|-------|---------|--------|
| `trf_ChargeCodes` | Classify charge codes | Rent/Service/Deposit categories |
| `trf_ChargeSchedule` | Main charge transformation | Annual amounts, CPI index |
| `trf_ChargeSchedule_Charges` | Filter valid charges | Rent and Service charges |
| `trf_Charges_All_Units` | Allocate to units | Charges per unit |
| `trf_SQFTs` | Area with date ranges | Contracted area per period |
| `trf_Charges_with_areas_amounts` | Add area info | Charges with sqm |
| `trf_Charges_with_Amount_local_cur` | Final processing | ItemId, FX info |

### 5.5 Other Queries

| Query | Purpose | Output |
|-------|---------|--------|
| `trf_FX_rates` | FX rate transformation | Clean rates for EUR conversion |
| `trf_Options` | Lease options processing | Break/Renewal options |
| `trf_BankGuarantees` | Bank guarantee aggregation | Amounts per lease |
| `trf_Security_Deposit` | Deposit processing | Amounts with date ranges |
| `trf_CPIIndexDetails` | CPI index unpivot | Monthly index values |

---

## 6. Parameter Tables

### 6.1 Test Mode Parameters

| Parameter | Type | Purpose |
|-----------|------|---------|
| `p_test_mode_asset_code` | Boolean | Enable single-asset filtering |
| `p_asset_code_for_test` | Text | Asset code for test mode |
| `p_lease_code_for_test` | Text | Lease code for test mode |

### 6.2 Mapping Tables

#### Param_Property_Mappings
Maps legacy property codes to standardized codes.

```m
{Old_Code, New_Code}
{"bomb14de", "bombur14"}
{"poper1de", "realestate1"}
...
```

#### Param_Unit_Rental_Type_Mappings
Standardizes rental type names.

```m
{Old_Value, New_Value}
{"Parking", "Parking Covered"}
{"Parking Indoor", "Parking Covered"}
...
```

#### Param_Parking_Covered_Codes
List of French charge codes indicating covered parking.

---

## 7. Error Checking

### 7.1 Type Error Detection

| Query | Purpose |
|-------|---------|
| `fx_Extract_TypeErrors` | Function to count type errors in a table |
| `Error_Table_names` | Dynamic list of tables to check |
| `Error_table_list` | Static list of tables (compressed) |
| `Error_Summary` | Error count per table, sorted |

### 7.2 ETL Quality Checks

The `ETL_Quality_Checks` query performs 8 validations:

| # | Check | Table | Threshold |
|---|-------|-------|-----------|
| 1 | Duplicate ItemId | trf_Leases | = 0 |
| 2 | Lease Start > End Date | trf_Leases | = 0 |
| 3 | Charge Start > End Date | trf_ChargeSchedule_Final | = 0 |
| 4 | Missing FX Rates | trf_FX_rates | = 0 |
| 5 | Null ItemId | trf_Leases | = 0 |
| 6 | Null Lease Code | trf_Leases | = 0 |
| 7 | Orphan Charges | trf_ChargeSchedule_Final | = 0 |
| 8 | Empty Tables | trf_Leases | > 0 |

---

## 8. Data Flow

### 8.1 Key Identifiers

| Identifier | Format | Example |
|------------|--------|---------|
| `Property_Code` | text | `dekor001` |
| `Lease_Code` | text | `T12345` |
| `Unit_Code` | text | `UNIT01` |
| `Prop_Unit_Code` | Property_Unit | `dekor001_UNIT01` |
| `Prop_Lease_Seq_Code` | Property_Lease_Sequence | `dekor001_T12345_1` |
| `ItemId` | Prop_Lease_Seq_Unit | `dekor001_T12345_1_UNIT01` |

### 8.2 Date Handling

- All dates parsed with `en-US` locale
- Default end date: `#date(2999, 12, 31)` for open-ended periods
- Date ranges created using self-join pattern

### 8.3 Currency Conversion

All amounts converted to EUR using `FX_Rate` calculated column:
1. If currency = EUR, rate = 1
2. Find rate within charge period
3. Fallback to latest available rate

---

## 9. Best Practices

### 9.1 Query Naming

- `stg_` : Staging (raw data)
- `trf_` : Transform (business logic)
- `Fact_` : Fact tables (model)
- `Ref_` : Reference/Dimension tables
- `Param_` : Parameter tables
- `fx_` : Functions
- `lu_` : Lookup tables (inline)

### 9.2 Performance

- Use `Table.Buffer()` for frequently referenced tables
- Apply filters early (especially in test mode)
- Avoid nested loops; prefer joins

### 9.3 Error Handling

- Replace errors with null using `Table.ReplaceErrorValues`
- Validate data with `ETL_Quality_Checks`
- Monitor `Error_Summary` after each refresh

### 9.4 Documentation

Each query should have:
```m
// ============================================================
// QueryName
// Purpose: What the query does
// Output: What it produces
// Dependencies: Required queries
// ============================================================
```

---

*Document created on January 14, 2026*
*Last updated: January 14, 2026*
