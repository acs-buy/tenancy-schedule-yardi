# DAX Reference - Tenancy Schedule (État Locatif)

> [Version Francaise](DAX_REFERENCE_FR.md) | English Version

Complete documentation of tables, calculated columns, and measures in the semantic model.

---

## Table of Contents

1. [Model Overview](#1-model-overview)
2. [Tables Summary](#2-tables-summary)
3. [Calculated Columns](#3-calculated-columns)
4. [Measures](#4-measures)
5. [Unused Columns Analysis](#5-unused-columns-analysis)

---

## 1. Model Overview

| Metric | Count |
|--------|-------|
| **Total Tables** | 22 |
| **Dimension Tables** | 6 |
| **Fact Tables** | 14 |
| **Utility Tables** | 2 |
| **Total Columns** | 182 |
| **Calculated Columns** | 30 |
| **Measures** | 78 |

---

## 2. Tables Summary

### 2.1 Dimension Tables (Ref_*)

| Table | Description | Key Column | Row Estimate |
|-------|-------------|------------|--------------|
| **Ref_Legal_Entities** | Legal entities and funds | `Legal entity Code` | 10-50 |
| **Ref_Assets** | Commercial properties | `Asset Code` | 50-200 |
| **Ref_Units** | Rental units | `Prop_Unit_Code` | 1,000-10,000 |
| **Ref_Leases** | Commercial leases | `ItemId` | 500-5,000 |
| **Ref_Valuators** | Asset valuators | `Valuator` | 5-20 |
| **Ref_Calculations** | Measure configuration | `Index` | ~100 |

### 2.2 Fact Tables (Fact_*)

| Table | Description | Foreign Key | Row Estimate |
|-------|-------------|-------------|--------------|
| **Fact_Lease_Schedule** | Rent/charges schedule | `ItemId` | 10,000+ |
| **Fact_Unit_Areas** | Unit areas per period | `Prop_Unit_Code` | 5,000+ |
| **Fact_Unit_BuiltAreas** | Built areas per period | `Prop_Unit_Code` | 5,000+ |
| **Fact_Lease_Options** | Break/renewal options | `Prop_Lease_Seq_code` | 1,000-5,000 |
| **Fact_FX_rates** | Currency exchange rates | N/A | 1,000+ |
| **Fact_Security_Deposit** | Security deposits | `Lease Code` | 500-2,000 |
| **Fact_BankGuarantees** | Bank guarantees | `Lease_Code` | 200-1,000 |
| **Fact_Free_Rents** | Free rent periods | `ItemId` | 500-2,000 |
| **Fact_Parking_rented** | Rented parking spaces | `ItemId` | 500-2,000 |
| **Fact_Deposit_Charges** | Deposit charges (France) | `Prop_Lease_Seq_Code` | 500-2,000 |
| **Fact_UnitsXrefLeases** | Unit-lease cross reference | `ItemId` | 2,000-10,000 |
| **Fact_Unit_Move_out** | Unit move-out tracking | `ItemId` | 500-2,000 |
| **Fact_Free_Rents_Measures** | Free rent measure names | N/A | 28 |
| **Fact_Step_Rents_Measures** | Step rent measure names | N/A | 27 |

### 2.3 Utility Tables

| Table | Description |
|-------|-------------|
| **Fact_Calendar** | Date dimension (15-year span) |
| **TimeStamp** | Yardi export metadata |

---

## 3. Calculated Columns

### 3.1 Ref_Assets (2 calculated columns)

| Column | Formula | Description |
|--------|---------|-------------|
| `Legal entity` | `RELATED(Ref_Legal_Entities[Legal entity])` | Legal entity name from parent table |
| `Fund` | `RELATED(Ref_Legal_Entities[Fund])` | Fund name from parent table |

### 3.2 Ref_Leases (13 calculated columns)

| Column | Formula Summary | Description |
|--------|-----------------|-------------|
| `Lease Term` | `DATEDIFF` with formatting | Duration as "X years Y months" or "Tacit renewal" |
| `Legal entity` | `LOOKUPVALUE` from Ref_Legal_Entities | Legal entity name |
| `Legal entity Code` | `LOOKUPVALUE` from Ref_Assets | Legal entity code |
| `Asset Name` | `LOOKUPVALUE` from Ref_Assets | Property name |
| `Asset Class Category` | `LOOKUPVALUE` from Ref_Assets | Main asset class |
| `Asset Class Sub Category` | `LOOKUPVALUE` from Ref_Assets | Asset sub-class |
| `Asset Address` | `LOOKUPVALUE` from Ref_Assets | Property address |
| `Country` | `LOOKUPVALUE` from Ref_Assets | Country name |
| `Asset Country` | `LOOKUPVALUE` from Ref_Assets | Country name (duplicate) |
| `Fund` | `LOOKUPVALUE` from Ref_Legal_Entities | Fund name |
| `Next Break Option Date` | `MINX(Fact_Lease_Options)` | Next available break date |
| `Lease_Start_Date` | Complex logic for renewal | Effective start date |
| `Disposition_Asset_Date` | Default to 2999-12-31 if blank | Asset disposal date |

### 3.3 Fact_Lease_Schedule (4 calculated columns)

| Column | Formula | Description |
|--------|---------|-------------|
| `FX_Rate` | Complex FX lookup | Exchange rate EUR (1.0 for EUR) |
| `Lease_Move_In_Date` | `RELATED(Ref_Leases)` | Tenant move-in date |
| `Lease Code` | `RELATED(Ref_Leases)` | Lease code |
| `Amendment_type` | `LOOKUPVALUE` from Fact_UnitsXrefLeases | Amendment type |

### 3.4 Fact_Free_Rents (3 calculated columns)

| Column | Formula | Description |
|--------|---------|-------------|
| `FX_Rate` | Complex FX lookup | Exchange rate to EUR |
| `Lease_Code` | String extraction from ItemId | Lease code |
| `Free rent (EUR)` | `[FX_Rate]*[Rent_Free_cur]` | Amount in EUR |

### 3.5 Fact_Deposit_Charges (2 calculated columns)

| Column | Formula | Description |
|--------|---------|-------------|
| `FX_Rate` | Complex FX lookup | Exchange rate to EUR |
| `Lease_Code` | String extraction | Lease code |

### 3.6 Fact_Parking_rented (2 calculated columns)

| Column | Formula | Description |
|--------|---------|-------------|
| `Lease_Move_In_Date` | `LOOKUPVALUE` from Ref_Leases | Move-in date |
| `Lease_Move_Out_Date` | `LOOKUPVALUE` from Ref_Leases | Move-out date |

### 3.7 Fact_UnitsXrefLeases (2 calculated columns)

| Column | Formula | Description |
|--------|---------|-------------|
| `Amendment_sequence` | String extraction | Amendment sequence number |
| `Amendment_type` | `LOOKUPVALUE` from Ref_Leases | Amendment type |

### 3.8 Fact_Calendar (1 calculated column)

| Column | Formula | Description |
|--------|---------|-------------|
| `Date Selector` | `SWITCH` formatting | "Today" or dd/MM/yyyy format |

---

## 4. Measures

### 4.1 Context Helper Measures (6 measures)

| Measure | Table | Description |
|---------|-------|-------------|
| `_ctx_Date` | Ref_Calculations | Selected date or TODAY() |
| `_ctx_ItemId` | Ref_Calculations | Current ItemId |
| `_ctx_Prop_Lease_Seq` | Ref_Calculations | Current Prop_Lease_Seq_Code |
| `_ctx_Prop_Unit_Code` | Ref_Calculations | Current Prop_Unit_Code |
| `_ctx_Lease_Code` | Ref_Calculations | Current Lease Code |
| `_ctx_IsVacancy` | Ref_Calculations | TRUE if lease is vacancy |

### 4.2 Area & Parking Measures (3 measures)

| Measure | Unit | Description |
|---------|------|-------------|
| `Rentable area (sqm)` | sqm | Total rentable area |
| `Built Area (sqm)` | sqm | Total built area |
| `Nb Parking (u)` | units | Number of parking spaces |

### 4.3 Rent & Charges Measures (15 measures)

| Measure | Unit | Description |
|---------|------|-------------|
| `Annual Rent (EUR/year)` | EUR/year | Total annual rent |
| `Annual Service Charges (EUR/year)` | EUR/year | Total annual service charges |
| `Annual Gross Rent (EUR/year)` | EUR/year | Rent + service charges |
| `Rent (EUR/month)` | EUR/month | Monthly rent |
| `Service Charges (EUR/month)` | EUR/month | Monthly service charges |
| `Rental Income (EUR/month)` | EUR/month | Monthly total income |
| `Annual Rent (EUR/sqm/year)` | EUR/sqm/year | Rent per sqm |
| `Annual Service Charges (EUR/sqm/year)` | EUR/sqm/year | Charges per sqm |
| `Annual Gross Rent (EUR/sqm/year)` | EUR/sqm/year | Gross rent per sqm |
| `Rent (EUR/sqm/month)` | EUR/sqm/month | Monthly rent per sqm |
| `Service Charges (EUR/sqm/month)` | EUR/sqm/month | Monthly charges per sqm |
| `Rental Income (EUR/sqm/month)` | EUR/sqm/month | Monthly income per sqm |
| `Invoice Frequency` | - | Billing frequency |
| `Free_rent (EUR)` | EUR | Free rent amount |
| `Built_Area` | sqm | Built area (Fact_Unit_BuiltAreas) |

### 4.4 Indexation Measures (11 measures)

| Measure | Description |
|---------|-------------|
| `CPI Index` | Indexation index code |
| `CPI Index Name` | Full index name |
| `Index Method` | Calculation method |
| `Last Index Value` | Last applied index value |
| `Last indexation date` | Date of last indexation |
| `Next Indexation date` | Date of next indexation |
| `Next Indexation month` | Month of next indexation |
| `Rent before last indexation (EUR/year)` | Annual rent before indexation |
| `Rent before last indexation (EUR/month)` | Monthly rent before indexation |
| `Last rent increase (EUR/year)` | Annual increase amount |
| `Last rent increase (EUR/month)` | Monthly increase amount |

### 4.5 Option Measures (8 measures)

| Measure | Description |
|---------|-------------|
| `Next Break Option Date` | Next break option date |
| `Remaining duration until break` | Days until break |
| `Remaining duration until end` | Days until lease end |
| `Option Type` | Type of option |
| `Option Initiator` | Who can exercise |
| `Option Renewal Type` | Renewal type |
| `Option Notice Date` | Notice deadline |
| `Option Expiration Date` | Option expiration |

### 4.6 Guarantee Measures (4 measures)

| Measure | Unit | Description |
|---------|------|-------------|
| `Deposit amount (EUR)` | EUR | Security deposit |
| `Bank guarantee (EUR)` | EUR | Bank guarantee amount |
| `Bank guarantee Expiration date` | - | Expiration date |
| `Issuing Bank` | - | Bank name |

### 4.7 WALT/WALB Measures (2 measures)

| Measure | Unit | Description |
|---------|------|-------------|
| `Compound WALB` | years | Weighted avg lease to break |
| `Compound WALT` | years | Weighted avg lease term |

### 4.8 Metadata Measures (2 measures)

| Measure | Description |
|---------|-------------|
| `Lease Start Date` | Effective start date |
| `Lease Term` | Duration or "Tacit renewal" |

### 4.9 Selector Measures (21 measures)

| Measure | Description |
|---------|-------------|
| `M_ItemId` | Selected ItemId |
| `M_Fund` | Selected Fund |
| `M_Legal_Entity_Code` | Selected Legal Entity Code |
| `M_Legal_Entity` | Selected Legal Entity |
| `M_Asset_Code` | Selected Asset Code |
| `M_Asset_Name` | Selected Asset Name |
| `M_Asset_Address` | Selected Asset Address |
| `M_Country` | Selected Country |
| `M_Asset_Class_Category` | Selected Asset Class |
| `M_Asset_Class_Sub_Category` | Selected Asset Sub-Class |
| `M_Lease_Code` | Selected Lease Code |
| `M_Lease_Name` | Selected Lease Name |
| `M_Lease_Type_Category` | Selected Lease Type Category |
| `M_Lease_Nature` | Selected Lease Nature |
| `M_Tenant_Activity` | Selected Tenant Activity |
| `M_Unit_Floor_Code` | Selected Floor Code |
| `M_Unit_Code` | Selected Unit Code |
| `M_Unit_Rental_Type` | Selected Rental Type |
| `M_Lease_End_Date` | Selected Lease End Date |
| `M_Lease_Move_Out_Date` | Selected Move Out Date |
| `M_Yardi_Export_Date` | Selected Export Date |

### 4.10 Internal/Dispatcher Measures (5 measures)

| Measure | Description |
|---------|-------------|
| `_Free_Rent_measures` | Dispatcher for free rent periods (9 slots) |
| `_Step_Rent_measures` | Dispatcher for step rent periods (9 slots) |
| `_Schedule_measures` | Main dispatcher (~500 lines) |
| `Is_Selected_lease_measure` | Lease selection filter |
| `Is_Selected_Valuator` | Valuator selection filter |
| `Is_Lease_With_Upcoming_Indexation` | Indexation filter |

---

## 5. Unused Columns Analysis

Based on automated analysis of column references across all TMDL files and DAX queries.

### 5.1 Potentially Unused Columns (19 columns)

These columns are not referenced in any measure, calculated column, or DAX query:

| Table | Column | Type | Recommendation |
|-------|--------|------|----------------|
| **Fact_Calendar** | `Year` | Regular | Consider removing or hiding |
| **Fact_FX_rates** | `To_Currency` | Regular | Always 'eur' - redundant |
| **Fact_Lease_Options** | `On or After Expiration Date` | Regular | Review if needed |
| **Fact_Lease_Options** | `Option Status` | Regular | Review if needed |
| **Fact_Lease_Options** | `Option Penalty` | Regular | Review if needed |
| **Fact_Lease_Options** | `Option Description` | Regular | Review if needed |
| **Fact_Lease_Options** | `Option Notes` | Regular | Review if needed |
| **Fact_Lease_Schedule** | `Index_Date` | Regular | Review if needed |
| **Fact_Lease_Schedule** | `Index_Month` | Regular | Review if needed |
| **Fact_Lease_Schedule** | `Amendment_type` | Calculated | Duplicate - remove |
| **Fact_Unit_BuiltAreas** | `Property_Code` | Regular | Redundant with Prop_Unit_Code |
| **Fact_UnitsXrefLeases** | `Property_Code` | Regular | Redundant with Prop_Unit_Code |
| **Fact_UnitsXrefLeases** | `Amendment_type` | Calculated | Only 1 ref - review |
| **Ref_Assets** | `Acquisition_Date` | Regular | Review if needed |
| **Ref_Calculations** | `Measure_name` | Regular | Legacy column |
| **Ref_Leases** | `Lease Type` | Regular | Review - similar to Lease Type Category |
| **Ref_Leases** | `Asset Country` | Calculated | Duplicate of Country - remove |
| **Ref_Units** | `Unit Code` | Regular | Redundant with Prop_Unit_Code |
| **TimeStamp** | `Yardi last filename` | Regular | Metadata - keep for audit |

### 5.2 Recommendations

#### High Priority - Safe to Remove:
1. **Ref_Leases[Asset Country]** - Exact duplicate of `Country` column
2. **Fact_Lease_Schedule[Amendment_type]** - Calculated but never used
3. **Fact_FX_rates[To_Currency]** - Always 'eur', redundant

#### Medium Priority - Review Before Removing:
1. **Fact_Lease_Options columns** - 5 columns not used (Status, Penalty, etc.)
2. **Property_Code columns** - Redundant with Prop_Unit_Code in 2 tables
3. **Ref_Units[Unit Code]** - Redundant with Prop_Unit_Code

#### Low Priority - Consider Keeping:
1. **Fact_Calendar[Year]** - May be useful for future reports
2. **TimeStamp[Yardi last filename]** - Audit trail
3. **Ref_Assets[Acquisition_Date]** - Business data

---

*Generated on: January 15, 2026*
*Analysis script: scripts/analyze_column_usage.py*
