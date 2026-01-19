# TECHNICAL ANALYSIS REPORT - Tenancy Schedule (État Locatif)

**Project:** Power BI Tenancy Schedule
**Version:** 2.0
**Date:** January 15, 2026
**Author:** Senior Data Engineer

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Project Overview](#2-project-overview)
3. [Data Model Architecture](#3-data-model-architecture)
4. [Power Query ETL Pipeline](#4-power-query-etl-pipeline)
5. [DAX Measures Analysis](#5-dax-measures-analysis)
6. [Strengths and Achievements](#6-strengths-and-achievements)
7. [Areas for Improvement](#7-areas-for-improvement)
8. [Quality Indicators](#8-quality-indicators)
9. [Business Glossary](#9-business-glossary)
10. [Technical References](#10-technical-references)

---

## 1. Executive Summary

### 1.1 Project Description

This Power BI project implements a comprehensive **Tenancy Schedule (État Locatif)** for commercial real estate lease management and analysis. The solution transforms data from the **Yardi** property management system into analytical dashboards covering:

- **4 countries**: France, Germany, Luxembourg, Spain
- **Multi-currency**: EUR (base), GBP, CHF, USD with dynamic conversion
- **~22 tables** in the semantic model
- **77 DAX measures** for business KPIs
- **89 Power Query queries** in the ETL pipeline

### 1.2 Key Statistics

| Metric | Value |
|--------|-------|
| Dimension tables (Ref_*) | 6 |
| Fact tables (Fact_*) | 15 |
| Support tables | 1 |
| DAX measures | 77 |
| DAX calculated columns | ~25 |
| Power Query queries | 89 |
| Relationships | 6 |
| ETL quality checks | 8 |

### 1.3 Overall Assessment

| Aspect | Rating | Comment |
|--------|--------|---------|
| ETL Architecture | ⭐⭐⭐⭐⭐ | Well-structured 4-layer pipeline (Staging → Transform → Load → Error) |
| Data Model | ⭐⭐⭐⭐ | Well-designed star schema with some optimization potential |
| DAX Measures | ⭐⭐⭐⭐ | Efficient dispatcher pattern, improved documentation |
| Documentation | ⭐⭐⭐⭐⭐ | Bilingual, comprehensive (ETL, DAX, business rules, quality) |
| Data Quality | ⭐⭐⭐⭐ | 8 automated checks + DAX validation |
| Maintainability | ⭐⭐⭐⭐ | Centralized parameter tables, detailed comments |

---

## 2. Project Overview

### 2.1 Business Context

The Tenancy Schedule is an essential tool for commercial real estate asset managers. It enables:

- **Lease tracking**: tenants, durations, options, amendments
- **Revenue analysis**: rents, charges, free rent periods, step rents
- **Risk management**: WALT, WALB, vacancy, indexation
- **Portfolio management**: multi-country, multi-currency, multi-entity

### 2.2 Data Sources

```
┌─────────────────────────────────────────────────────────────────┐
│  YARDI (Property Management System)                             │
│  ├── Commercial properties (stg_CommProperties)                 │
│  ├── Leases (stg_CommLeases)                                    │
│  ├── Charge schedules (stg_CommChargeSchedules)                 │
│  ├── Rental units (stg_CommUnits)                               │
│  ├── Lease options (stg_CommOptions)                            │
│  ├── Exchange rates (stg_IntCurrencyExchangeRates)              │
│  ├── Bank guarantees (stg_CommBankGuarantees)                   │
│  ├── Security deposits (stg_EuroCommLeaseDeposits)              │
│  └── CPI indices (stg_CommCPIIndexDetails)                      │
└─────────────────────────────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────────────────────────────┐
│  Microsoft Fabric Dataflow                                      │
│  Workspace: "Tenancy Schedule Real Estate"                              │
│  Refresh: Daily                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### 2.3 Functional Scope

| Domain | Features |
|--------|----------|
| **Leases** | Contract tracking, amendments, types (commercial, residential), natures (3-6-9, firm) |
| **Rents** | Gross/net rents, service charges, parking, currency conversion |
| **Indexation** | ILC, ILAT, ICC indices, methods (relative, base, fixed), next revisions |
| **Options** | Breaks, renewals, notice periods, penalties |
| **Vacancy** | Automatic detection, WALT/WALB calculation |
| **Guarantees** | Deposits, bank guarantees, expiration dates |
| **Free Rent** | Grace periods (up to 9 periods per lease) |
| **Step Rent** | Progressive rents (up to 9 steps per lease) |

---

## 3. Data Model Architecture

### 3.1 Relational Schema

```
                    ┌──────────────────────┐
                    │  Ref_Legal_Entities  │
                    │  ├─ Legal entity Code│ (PK)
                    │  ├─ Legal entity     │
                    │  └─ Fund             │
                    └──────────┬───────────┘
                               │ (1)
                               ▼ (*)
                    ┌──────────────────────┐
                    │     Ref_Assets       │
                    │  ├─ Asset Code       │ (PK)
                    │  ├─ Legal entity Code│ (FK)
                    │  ├─ Country          │
                    │  ├─ Valuator         │
                    │  └─ ...12 columns    │
                    └──────────┬───────────┘
                               │ (1)
              ┌────────────────┴────────────────┐
              ▼ (*)                             ▼ (*)
┌──────────────────────┐            ┌──────────────────────┐
│     Ref_Units        │            │  Fact_Unit_BuiltAreas│
│  ├─ Prop_Unit_Code   │ (PK)       │  ├─ Property_Code    │
│  ├─ Asset Code       │ (FK)       │  └─ Built Area       │
│  └─ Unit Rental_Type │            └──────────────────────┘
└──────────┬───────────┘
           │ (1)
           ▼ (*)
┌──────────────────────┐
│     Ref_Leases       │
│  ├─ ItemId           │ (PK)
│  ├─ Prop_Unit_Code   │ (FK)
│  ├─ Prop_Lease_Seq   │
│  └─ ...31 columns    │ (8 DAX calculated)
└──────────┬───────────┘
           │ (1)
           ├──────────────────┬──────────────────┐
           ▼ (*)              ▼ (*)              ▼ (*)
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│Fact_Lease_Schedule│  │ Fact_Free_Rents │  │Fact_Lease_Options│
│ ├─ ItemId (FK)   │  │ ├─ ItemId (FK)  │  │├─ Prop_Lease_Seq │
│ ├─ FX_Rate (calc)│  │ └─ Amounts      │  │└─ Option dates   │
│ └─ 28 columns    │  └─────────────────┘  └──────────────────┘
└──────────────────┘
        ↕ (bidirectional)
```

### 3.2 Table Inventory

#### Dimension Tables (Ref_*)

| Table | Columns | Measures | Type | Description |
|-------|---------|----------|------|-------------|
| **Ref_Assets** | 12 | 0 | Source | Real estate assets with legal entity and country |
| **Ref_Legal_Entities** | 3 | 0 | Source | Legal entities and funds |
| **Ref_Leases** | 31 | 0 | Calculated | Leases with 8 DAX calculated columns |
| **Ref_Units** | 5 | 0 | Source | Rental units |
| **Ref_Valuators** | 1 | 0 | Source | Asset valuators |
| **Ref_Calculations** | 2 | 77 | Source | Pivot table for measure dispatcher |

#### Fact Tables (Fact_*)

| Table | Columns | Type | Description |
|-------|---------|------|-------------|
| **Fact_Lease_Schedule** | 28 | Calculated | Schedules with dynamic FX_Rate calculation |
| **Fact_Free_Rents** | 15 | Source | Free rent periods |
| **Fact_Free_Rents_Measures** | 1 | Source | Helper for free rent dispatcher |
| **Fact_Step_Rents_Measures** | 1 | Source | Helper for step rent dispatcher |
| **Fact_Unit_Areas** | 5 | Source | Contracted areas per period |
| **Fact_Unit_BuiltAreas** | 8 | Source | Built areas |
| **Fact_Parking_rented** | 11 | Calculated | Aggregated rented parking |
| **Fact_Unit_Move_out** | 4 | Source | Move-out events |
| **Fact_Lease_Options** | 11 | Source | Lease options (break, renewal) |
| **Fact_FX_rates** | 6 | Source | Exchange rates by currency and date |
| **Fact_Security_Deposit** | 4 | Source | Security deposits |
| **Fact_Deposit_Charges** | 12 | Calculated | Deposit charge details |
| **Fact_BankGuarantees** | 6 | Source | Bank guarantees |
| **Fact_Calendar** | 3 | Calculated | Time dimension |
| **Fact_UnitsXrefLeases** | 13 | Calculated | Unit-lease junction table |

### 3.3 Defined Relationships

| From | To | Type | Cardinality | Cross-filter |
|------|----|----|-------------|--------------|
| Ref_Assets | Ref_Legal_Entities | Legal entity Code | M:1 | Single |
| Ref_Units | Ref_Assets | Asset Code | M:1 | Single |
| Ref_Leases | Ref_Units | Prop_Unit_Code | M:1 | Single |
| Fact_Lease_Schedule | Ref_Leases | ItemId | M:1 | **Both** |
| Fact_Free_Rents | Ref_Leases | ItemId | M:1 | Single |
| Fact_Unit_BuiltAreas | Ref_Assets | Property_Code | M:1 | Single |

**Important Note:** `Fact_Calendar` has NO direct relationship. Time filtering uses TREATAS or FILTER patterns in DAX measures.

---

## 4. Power Query ETL Pipeline

### 4.1 Layered Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│ PARAMETER LAYER (7 elements)                                            │
│ ├── Configuration: p_test_mode_asset_code, p_asset_code_for_test        │
│ ├── Lookups: Param_Property_Mappings, Param_Unit_Rental_Type_Mappings   │
│ ├── Filters: Param_Parking_Covered_Codes                                │
│ └── Functions: fx_Extract_TypeErrors                                    │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ STAGING LAYER (19 queries) - Raw extraction from Yardi                  │
│ ├── Properties: stg_CommProperties, stg_CommPropAttributes              │
│ ├── Leases: stg_CommLeases, stg_Lease_Types                             │
│ ├── Charges: stg_CommChargeSchedules, stg_CommonChargeCodes             │
│ ├── Units: stg_CommUnits, stg_CommUnitXrefs, stg_CommSQFTs              │
│ ├── Options: stg_CommOptions                                            │
│ ├── Finance: stg_IntCurrencyExchangeRates, stg_CommBankGuarantees       │
│ ├── Deposits: stg_EuroCommLeaseDeposits, stg_CommLeaseDep_report        │
│ ├── Indices: stg_CommCPIIndexDetails                                    │
│ └── Reference: stg_countries_codes, stg_Valuators, stg_ICG              │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ TRANSFORMATION LAYER (55 queries) - Business logic                      │
│                                                                         │
│ Foundations (5):                                                        │
│   trf_Asset_List, trf_Assets, trf_Units, trf_Units_enhanced,            │
│   trf_Entities                                                          │
│                                                                         │
│ Leases (6):                                                             │
│   trf_Leases, trf_Lease_Vacancy_attributes,                             │
│   trf_Asset_Vacancy_attributes, trf_UnitsXrefLeases,                    │
│   trf_UnitsXrefLeases_enhanced, trf_UnitsXrefLeases_vacancy             │
│                                                                         │
│ Charges - Complete Pipeline (20+):                                      │
│   trf_ChargeSchedule → trf_ChargeCodes →                                │
│   trf_ChargeSchedule_Charges → trf_Charges_All_Units →                  │
│   trf_Charges_with_areas_amounts → trf_ChargeSchedule_Currency →        │
│   trf_Charges_with_Amount_local_cur → trf_RentCharges_Data              │
│                                                                         │
│ Specialized (10+):                                                      │
│   trf_FX_rates, trf_Options, trf_Security_Deposit,                      │
│   trf_BankGuarantees, trf_Parking_rented, trf_Free_Rents_local_cur,     │
│   trf_CPIIndexDetails, trf_ChargeSchedule_Indexation                    │
│                                                                         │
│ Exports (10+):                                                          │
│   trf_SQFTs, trf_SQFTs_BuildArea, trf_RentCharges_*,                    │
│   trf_Deposit_Charges, trf_Evaluator_list                               │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ QUALITY CONTROL LAYER (3 queries)                                       │
│ ├── ETL_Quality_Checks: 8 automated validations                         │
│ ├── Error_Summary: Type error detection                                 │
│ └── Error_Table_names: Metadata for tables with errors                  │
└─────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Pipeline Statistics

| Metric | Value |
|--------|-------|
| Total queries | 89 |
| Transformation steps | 500+ |
| Table.NestedJoin operations | 48 |
| Table.ExpandTableColumn operations | 42 |
| Table.Group operations | 16 |
| Table.SelectRows operations | 51 |
| Table.AddColumn operations | 77 |

### 4.3 Parameter Tables

| Parameter | Format | Usage |
|-----------|--------|-------|
| `Param_Property_Mappings` | [New_Code, Old_Code] | Property code standardization (22 mappings) |
| `Param_Unit_Rental_Type_Mappings` | [Old_Value, New_Value] | Type normalization (Retail c → Retail) |
| `Param_Parking_Covered_Codes` | [Charge_Code] | French codes for covered parking (11 codes) |

### 4.4 ETL Quality Checks

| # | Category | Check | Table | Threshold | Status if Failed |
|---|----------|-------|-------|-----------|------------------|
| 1 | DUPLICATES | Duplicate ItemId | trf_Leases | = 0 | ERROR |
| 2 | DATE CONSISTENCY | Start date > end date (lease) | trf_Leases | = 0 | ERROR |
| 3 | DATE CONSISTENCY | Start date > end date (charge) | trf_ChargeSchedule_Final | = 0 | ERROR |
| 4 | CURRENCY | Missing exchange rates | trf_FX_rates | = 0 | ERROR |
| 5 | NULL VALUES | Null ItemId | trf_Leases | = 0 | ERROR |
| 6 | NULL VALUES | Null Lease Code | trf_Leases | = 0 | ERROR |
| 7 | ORPHAN RECORDS | Charges without lease | trf_ChargeSchedule_Final | = 0 | WARNING |
| 8 | ROW COUNTS | Lease table not empty | trf_Leases | > 0 | ERROR |

---

## 5. DAX Measures Analysis

### 5.1 Dispatcher Architecture

The model uses a **centralized dispatcher pattern** in `Ref_Calculations` with the `_Schedule_measures` measure that routes to 45+ specialized measures based on Index:

```dax
_Schedule_measures =
VAR _Dim_Id = SELECTEDVALUE(Ref_Calculations[Index])
RETURN SWITCH(
    _Dim_Id,
    // Area & Parking
    2, [Rentable area (sqm)],
    3, [Nb Parking (u)],
    53, [Built Area (sqm)],

    // Monthly Rents
    4, [Rent (€/month)],
    5, [Rent (€/sqm/month)],
    ...

    // Annual Rents
    10, [Annual Rent (€/year)],
    11, [Annual Rent (€/sqm/year)],
    ...

    // Indexation
    22, [CPI Index],
    23, [Last Index Value],
    ...

    // Options
    31, [Next Break Option Date],
    ...

    // WALT/WALB
    39, [Compound WALB],
    40, [Compound WALT],
    ...

    BLANK()
)
```

### 5.2 Measures Inventory by Category

#### Context Measures (_ctx_*)

| Measure | Returns | Usage |
|---------|---------|-------|
| `_ctx_Date` | Selected date or TODAY | Time filtering |
| `_ctx_ItemId` | ItemId in context | Lease identification |
| `_ctx_Prop_Lease_Seq` | Prop_Lease_Seq code | Lease key |
| `_ctx_Prop_Unit_Code` | Unit code | Unit identification |
| `_ctx_Lease_Code` | Lease code | Contract reference |
| `_ctx_IsVacancy` | Boolean | Vacancy detection |

#### Area Measures

| Index | Measure | Description |
|-------|---------|-------------|
| 2 | `Rentable area (sqm)` | Contracted rental area |
| 3 | `Nb Parking (u)` | Number of parking spaces (scheduled + future) |
| 53 | `Built Area (sqm)` | Built area |

#### Rent Measures (Monthly/Annual)

| Index | Measure | Description |
|-------|---------|-------------|
| 4-9 | Monthly rents | Rent, Service Charges, Rental Income (€/month, €/sqm/month) |
| 10-15 | Annual rents | Annual Rent, Service Charges, Gross Rent (€/year, €/sqm/year) |

#### Indexation Measures

| Index | Measure | Description |
|-------|---------|-------------|
| 22 | `CPI Index` | Current index code |
| 23 | `Last Index Value` | Previous index value |
| 24-25 | `Rent before last indexation` | Rent before revision (month/year) |
| 26 | `Last indexation date` | Last indexation date |
| 27-28 | `Last rent increase` | Last revision increase |
| 29 | `Next Indexation date` | Next indexation date |
| 30 | `Next Indexation month` | Next indexation month |
| 47 | `Index Method` | Method (Relative, Base, Fixed) |
| 50 | `CPI Index Name` | Name (ILC, ILAT, ICC) |

#### Option Measures

| Index | Measure | Description |
|-------|---------|-------------|
| 31 | `Next Break Option Date` | Next break date |
| 32 | `Remaining duration until break` | Days until break |
| 33 | `Remaining duration until end` | Days until end |
| 34-38 | Various options | Type, Initiator, Renewal, Notice, Expiration |

#### WALT/WALB Measures

| Index | Measure | Formula |
|-------|---------|---------|
| 39 | `Compound WALB` | (Days remaining until break / 360) × (Lease rent / Total rent) |
| 40 | `Compound WALT` | (Days remaining until end / 360) × (Lease rent / Total rent) |

#### Guarantee Measures

| Index | Measure | Description |
|-------|---------|-------------|
| 41 | `Deposit amount (€)` | Security deposit in EUR |
| 42 | `Bank guarantee (€)` | Bank guarantee amount |
| 43 | `Bank guarantee Expiration date` | Guarantee expiration date |
| 44 | `Issuing Bank` | Issuing bank |

### 5.3 Critical Calculated Columns

#### Ref_Leases (8 DAX columns)

| Column | Complexity | Description |
|--------|------------|-------------|
| `Lease_Start_Date` | Medium | Original vs renewal start date |
| `Lease_Term` | Medium | Formatted duration with "Tacit renewal" handling |
| `Next Break Option Date` | High | Lookup in Fact_Lease_Options |
| `Country` | Low | Lookup from Ref_Assets |
| `Legal entity` | Low | Legal entity lookup |
| `Legal entity Code` | Low | Entity code lookup |
| `Asset_*` | Low | Multiple asset attribute lookups |

#### Fact_Lease_Schedule (3 DAX columns)

| Column | Complexity | Description |
|--------|------------|-------------|
| `FX_Rate` | **High** | Currency conversion with fallback logic |
| `Amendment_type` | Low | Amendment type lookup |
| `Invalid_Schedule_Dates` | Low | Invalid dates flag (Start > End) |

### 5.4 Selection Measure `Is_Selected_lease_measure`

This complex measure (~130 lines) determines if a lease is active at a given date:

```dax
// Simplified logic
1. Filter Fact_UnitsXrefLeases by active period
2. Exclude leases with move-out
3. Exclude units with move-out
4. Select most recent amendment (MaxAmendSeq)
5. Handle special cases: parking, vacancy, assignment
```

---

## 6. Strengths and Achievements

### 6.1 Exemplary ETL Architecture

✅ **Well-structured 4-layer pipeline** with clear separation (Parameters → Staging → Transform → Error Check)

✅ **Consistent naming** with standardized prefixes:
- `stg_*`: Staging
- `trf_*`: Transform
- `Ref_*`: Dimension
- `Fact_*`: Fact
- `p_*` / `Param_*`: Parameters
- `fx_*`: Functions

✅ **Centralized parameter tables** for mappings (properties, types, parking codes)

✅ **Detailed comments** in each Power Query expression with:
- Standardized header (Purpose, Output, Dependencies)
- Step-by-step comments in English

### 6.2 Robust Data Model

✅ **Well-designed star schema** with clear dimension/fact separation

✅ **Efficient dispatcher pattern** enabling a single measure for reports

✅ **Junction tables** (Fact_UnitsXrefLeases) for complex relationships

✅ **Multi-currency handling** with Fact_FX_rates table and dynamic FX_Rate calculation

### 6.3 Quality and Documentation

✅ **8 automated quality checks** in the ETL pipeline

✅ **Complete bilingual documentation**:
- Business rules (FR/EN)
- Power Query documentation (FR/EN)
- DAX reference (FR/EN)
- Data dictionary (FR/EN)
- Error monitoring (FR/EN)

✅ **Post-refresh DAX validation query** (Data_Quality_Check.dax)

### 6.4 Advanced Business Features

✅ **Amendment management** with sequencing and most recent selection

✅ **Tacit renewal** (France) integrated in duration calculation

✅ **Up to 9 periods** of free rent and step rent per lease

✅ **Compound WALT/WALB** weighted by rents

✅ **Multi-index indexation** (ILC, ILAT, ICC) with various methods

---

## 7. Areas for Improvement

### 7.1 Completed Structural Improvements ✅

| Improvement | Status | Description |
|-------------|--------|-------------|
| Test code removal | ✅ Done | `*_Test` measures removed |
| Mapping tables | ✅ Done | Param_Property_Mappings created |
| Business rules documentation | ✅ Done | BUSINESS_RULES.md / REGLES_METIER.md |
| ETL quality checks | ✅ Done | ETL_Quality_Checks with 8 validations |
| ETL documentation | ✅ Done | POWER_QUERY.md / POWER_QUERY_FR.md |

### 7.2 Recommended Future Improvements

#### High Priority

| Recommendation | Impact | Effort |
|----------------|--------|--------|
| **Regression tests**: Automatic comparison of totals after refresh | High | Medium |
| **Quality check alerts**: Notification if ETL_Quality_Checks fails | High | Low |
| **Fact_Calendar validation**: Add missing dates if gaps detected | Medium | Low |

#### Medium Priority

| Recommendation | Impact | Effort |
|----------------|--------|--------|
| **Intermediate table caching**: Strategic Table.Buffer() addition | Medium | Medium |
| **Temporal partitioning**: Separate historical/current data | Medium | High |
| **Audit trail**: Log parameter modifications | Low | Medium |

### 7.3 Non-Existent Queries in Documentation

During analysis, the following documented queries were found not to exist:

| Documented Query | Current Equivalent |
|------------------|-------------------|
| `trf_ChargeSchedule_Final` | `trf_Charges_All_Units_with_period_area` or `trf_Charges_Combine` |
| `trf_Charges_perUnit` | `trf_Charges_All_Units` |

**Action:** Update documentation to reference correct names.

---

## 8. Quality Indicators

### 8.1 Complexity Metrics

| Metric | Value | Threshold | Status |
|--------|-------|-----------|--------|
| Max lines per DAX measure | ~130 | < 150 | ✅ OK |
| DAX calculated columns | ~25 | < 30 | ✅ OK |
| ETL dependency depth | 4 levels | < 5 | ✅ OK |
| Tables with errors | Variable | = 0 | ⚠️ Monitor |

### 8.2 Check Coverage

| Domain | Checks | Coverage |
|--------|--------|----------|
| Key integrity | 3 (duplicates, nulls) | ✅ Complete |
| Date consistency | 2 (start/end) | ✅ Complete |
| Referential integrity | 1 (orphan charges) | ⚠️ Partial |
| Currencies | 1 (FX rates) | ✅ Complete |
| Volume | 1 (empty tables) | ⚠️ Basic |

### 8.3 Best Practices Observed

| Practice | Implementation | Rating |
|----------|----------------|--------|
| Consistent naming | Standardized prefixes | ⭐⭐⭐⭐⭐ |
| Code documentation | Bilingual comments | ⭐⭐⭐⭐⭐ |
| Layer separation | 4 ETL layers | ⭐⭐⭐⭐⭐ |
| Parameterization | Param_* tables | ⭐⭐⭐⭐⭐ |
| Error handling | ETL_Quality_Checks | ⭐⭐⭐⭐ |
| Automated tests | DAX validation query | ⭐⭐⭐ |

---

## 9. Business Glossary

| Term | Description |
|------|-------------|
| **Tenancy Schedule** | Summary table of leases in a real estate portfolio |
| **État Locatif** | French term for Tenancy Schedule |
| **ItemId** | Unique identifier combining Asset_Lease_Unit |
| **Prop_Lease_Seq_Code** | Property + lease + amendment sequence code |
| **WALT** | Weighted Average Lease Term - Weighted average duration to lease end |
| **WALB** | Weighted Average Lease to Break - Duration until next exit option |
| **Tacit Renewal** | Automatic lease extension (France) |
| **CPI Index** | Consumer Price Index for rent indexation |
| **ILC** | Indice des Loyers Commerciaux - Commercial Rent Index (France) |
| **ILAT** | Indice des Loyers des Activités Tertiaires - Tertiary Activity Rent Index (France) |
| **ICC** | Indice du Coût de la Construction - Construction Cost Index (France) |
| **Break Option** | Early lease termination option |
| **Amendment** | Lease contract amendment |
| **FX Rate** | Exchange rate for EUR conversion |

---

## 10. Technical References

### 10.1 File Structure

```
Tenancy Schedule.SemanticModel/
├── definition/
│   ├── model.tmdl              # Configuration + query groups (110 lines)
│   ├── relationships.tmdl      # 6 defined relationships
│   ├── expressions.tmdl        # 89 Power Query queries (3,898 lines)
│   ├── tables/
│   │   ├── Ref_*.tmdl          # 6 dimension tables
│   │   └── Fact_*.tmdl         # 15 fact tables
│   └── cultures/
│       └── en-US.tmdl          # Regional settings
└── DAXQueries/
    ├── TS_Global_Format.dax        # Full export (71 columns)
    ├── TS_French_Rent_Charges.dax  # France rent export (32 columns)
    ├── TS_French_Free_Rent.dax     # France free rent export (12 columns)
    └── Data_Quality_Check.dax      # Post-refresh validation
```

### 10.2 Model Configuration

| Parameter | Value |
|-----------|-------|
| Source culture | fr-FR |
| Display culture | en-US |
| Base currency | EUR |
| Time Intelligence | Disabled |
| Implicit measures | Discouraged |
| Data mode | Legacy + Return null on error |

### 10.3 Related Documentation

| Document | Path |
|----------|------|
| Data Dictionary | `docs/data-dictionary/DATA_DICTIONARY.md` |
| DAX Reference | `docs/dax/DAX_REFERENCE.md` |
| Power Query Documentation | `docs/etl/POWER_QUERY.md` |
| Business Rules | `docs/business-rules/BUSINESS_RULES.md` |
| Error Monitoring | `docs/quality/ERROR_MONITORING.md` |

---

**End of Report**

*Document generated on January 15, 2026*
*Last updated: January 15, 2026*
