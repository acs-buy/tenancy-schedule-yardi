# Data Dictionary - Tenancy Schedule (État Locatif)

> [Version Francaise](DICTIONNAIRE_DONNEES.md) | English Version

This document describes the data model structure, tables, columns, and measures.

**Source:** [schema/data_dictionary.yaml](schema/data_dictionary.yaml)

---

## Table of Contents

1. [Overview](#1-overview)
2. [Dimension Tables](#2-dimension-tables)
3. [Fact Tables](#3-fact-tables)
4. [Relationships](#4-relationships)
5. [Measures](#5-measures)
6. [Key Identifiers](#6-key-identifiers)

---

## 1. Overview

### Project Information

| Attribute | Value |
|-----------|-------|
| **Project** | Tenancy Schedule (État Locatif) |
| **Description** | Commercial real estate lease management dashboard |
| **Base Currency** | EUR |
| **Source System** | Yardi |
| **Data Refresh** | Daily via Microsoft Fabric Dataflow |

### Supported Countries

| Country | Currency | Indexation Indices |
|---------|----------|-------------------|
| France | EUR | ILC, ILAT, ICC |
| Germany | EUR | CPI |
| Luxembourg | EUR | CPI |
| Spain | EUR | IPC |

---

## 2. Dimension Tables

### 2.1 Ref_Legal_Entities

**Description:** Legal entities and investment funds

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `Legal entity Code` | string | PK | No | Unique identifier for the legal entity |
| `Legal entity` | string | | No | Full name of the legal entity |
| `Fund` | string | | No | Investment fund name (defaults to 'OTHER FUND' if empty) |

**Source Query:** `trf_Entities`
**Grain:** One row per legal entity
**Row Estimate:** 10-50

---

### 2.2 Ref_Assets

**Description:** Commercial real estate properties

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `Asset Code` | string | PK | No | Unique identifier for the property |
| `Asset Name` | string | | No | Property name |
| `Legal entity Code` | string | FK | No | Foreign key to Ref_Legal_Entities |
| `Country Name` | string | | No | Country where property is located |
| `Asset Address` | string | | Yes | Full address of the property |
| `Asset Class Category` | string | | Yes | Main asset class (Office, Retail, Industrial, etc.) |
| `Asset Class Sub Category` | string | | Yes | Sub-category of asset class |
| `Valuator` | string | | Yes | Asset valuator/appraiser |
| `Legal entity` | string | Calc | | Legal entity name (RELATED) |
| `Fund` | string | Calc | | Fund name (RELATED) |
| `Acquisition_Date` | date | | Yes | Date the property was acquired |
| `Disposition_Asset_Date` | date | | Yes | Date the property was sold/disposed |

**Source Query:** `trf_Assets`
**Grain:** One row per property/asset
**Row Estimate:** 50-200

---

### 2.3 Ref_Units

**Description:** Rental units within properties

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `Prop_Unit_Code` | string | PK | No | Composite key: Property_Code + Unit_Code |
| `Asset Code` | string | FK | No | Foreign key to Ref_Assets |
| `Unit Code` | string | | No | Unit identifier within the property |
| `Unit Floor_Code` | string | | Yes | Floor code where unit is located |
| `Unit Rental_Type` | string | | Yes | Type of rental space (Office, Retail, Parking, etc.) |

**Source Query:** `trf_Units_enhanced`
**Grain:** One row per rental unit
**Row Estimate:** 1000-10000
**Hidden:** Yes

---

### 2.4 Ref_Leases

**Description:** Commercial leases with tenant and term information

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `ItemId` | string | PK | No | Unique identifier: AssetCode_LeaseCode_Sequence_UnitCode |
| `Prop_Lease_Seq_Code` | string | | No | Lease identifier with amendment sequence |
| `Lease Code` | string | | No | Original lease code from Yardi |
| `Lease Name` | string | | No | Tenant/Lease name |
| `Asset Code` | string | FK | No | Foreign key to Ref_Assets |
| `Prop_Unit_Code` | string | FK | No | Foreign key to Ref_Units |
| `Unit_Code` | string | | No | Unit code within property |
| `Unit Floor_Code` | string | | Yes | Floor where unit is located |
| `Unit Rental_Type` | string | | Yes | Type of rental space |
| `Lease_Start_Date_Amendment` | date | | No | Start date of current amendment |
| `Lease_End_Date` | date | | Yes | End date of lease (blank for tacit renewal) |
| `Lease_Move_In_Date` | date | | Yes | Tenant move-in date |
| `Lease_Move_Out_Date` | date | | Yes | Tenant move-out date |
| `Lease Type` | string | | Yes | Type of lease contract |
| `Lease Type Category` | string | | Yes | Category of lease type |
| `Amendment Type` | string | | Yes | Type of amendment (Original Lease, Renewal, Modification) |
| `Lease Nature` | string | | Yes | Nature of the lease |
| `Tenant activity` | string | | Yes | Business activity of tenant (ICG code) |
| `Lease_Start_Date` | date | Calc | | Effective start date (original or renewal) |
| `Lease Term` | string | Calc | | Lease duration formatted or 'Tacit renewal' |
| `Next Break Option Date` | date | Calc | | Next available break option |
| `Country` | string | Calc | | Country from Ref_Assets |
| `Asset Name` | string | Calc | | Asset name from Ref_Assets |
| `Legal entity Code` | string | Calc | | Legal entity code from Ref_Assets |
| `Legal entity` | string | Calc | | Legal entity name |
| `Fund` | string | Calc | | Fund name |
| `Asset Class Category` | string | Calc | | Asset class from Ref_Assets |
| `Asset Class Sub Category` | string | Calc | | Asset sub-class from Ref_Assets |
| `Asset Address` | string | Calc | | Address from Ref_Assets |
| `Disposition_Asset_Date` | date | Calc | | Asset disposal date (default 2999-12-31) |

**Source Query:** `trf_Leases`
**Grain:** One row per lease-unit combination (ItemId)
**Row Estimate:** 500-5000

---

### 2.5 Ref_Calculations

**Description:** Configuration table for dynamic measure selection

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `Index` | integer | PK | No | Unique index for SWITCH pattern in _Schedule_measures |
| `Category` | string | | No | Category grouping for measures |
| `Name` | string | | No | Display name of the measure |

**Grain:** One row per KPI/measure
**Row Estimate:** ~100

---

## 3. Fact Tables

### 3.1 Fact_Lease_Schedule

**Description:** Rent and service charge schedule with currency conversion

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `ItemId` | string | FK | No | Foreign key to Ref_Leases |
| `Prop_Lease_Seq_Code` | string | | No | Lease identifier with amendment sequence |
| `Prop_Unit_Code` | string | | No | Unit identifier |
| `Charge Type` | string | | No | Type of charge (Rent Charges, Service Charges) |
| `Annual_Amount_cur` | decimal | | No | Annual amount in original currency |
| `Currency` | string | | No | Original currency code |
| `FX_Rate` | decimal | Calc | | Exchange rate to EUR |
| `Rent_Increase_Start_Date` | date | | No | Start date of rent period |
| `Rent_Increase_End_Date` | date | | No | End date of rent period |
| `CPI Index` | string | | Yes | Indexation index code |
| `Index Name` | string | | Yes | Full name of indexation index |
| `Index Method` | string | | Yes | Indexation calculation method |
| `Index_Date` | date | | Yes | Date of last indexation |
| `Last Index Value` | decimal | | Yes | Last applied index value |
| `Next Indexation date` | date | | Yes | Date of next scheduled indexation |
| `Next Indexation month` | string | | Yes | Month of next indexation |
| `Previous Indexation date` | date | | Yes | Date of previous indexation |
| `Invoice Frequency` | string | | Yes | Billing frequency |
| `Rate_provider` | string | | Yes | FX rate provider |
| `Rate_Type` | string | | Yes | Type of FX rate |
| `Rent Indexation Increase` | string | | Yes | Flag indicating indexation increase |
| `Lease_Move_In_Date` | date | Calc | | Move-in date from Ref_Leases |
| `Lease Code` | string | Calc | | Lease code from Ref_Leases |

**Source Query:** `trf_Rent_Charges_with_Amount_local_cur`
**Grain:** One row per charge line per period per unit
**Row Estimate:** 10000+
**Hidden:** Yes

---

### 3.2 Fact_Unit_Areas

**Description:** Rentable areas and parking counts per unit per period

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `Prop_Unit_Code` | string | FK | No | Foreign key to Ref_Units |
| `Date Start` | date | | No | Start of validity period |
| `Date End` | date | | No | End of validity period |
| `Contracted Area` | decimal | | Yes | Rentable area in square meters |
| `Nb Parking` | decimal | | Yes | Number of parking spaces |

**Source Query:** `trf_SQFTs`
**Grain:** One row per unit per validity period
**Row Estimate:** 5000+
**Hidden:** Yes

---

### 3.3 Fact_Lease_Options

**Description:** Break, renewal, and purchase options for leases

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `Prop_Lease_Seq_code` | string | FK | No | Foreign key to lease |
| `Option Type` | string | | No | Type of option (Break, Renewal, Purchase) |
| `Option Expiration Date` | date | | No | Date when option expires |
| `Option Notice Date` | date | | Yes | Deadline for exercising option |
| `Option Status` | string | | Yes | Current status of option |
| `Option Initiator` | string | | Yes | Who can exercise (Tenant, Landlord, Both) |
| `Option Renewal Type` | string | | Yes | Type of renewal |
| `Option Penalty` | decimal | | Yes | Penalty amount for exercising option |
| `Option Description` | string | | Yes | Description of the option |
| `Option Notes` | string | | Yes | Additional notes |

**Source Query:** `trf_Options`
**Grain:** One row per option per lease
**Row Estimate:** 1000-5000
**Hidden:** Yes

---

### 3.4 Fact_FX_rates

**Description:** Currency exchange rates for conversion to EUR

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `From_Currency` | string | | No | Source currency code |
| `To_Currency` | string | | No | Target currency (always 'eur') |
| `FX_Date` | date | | No | Date of the exchange rate |
| `FX_Rate` | decimal | | No | Exchange rate value |
| `Provider_Name` | string | | Yes | Rate provider name |
| `Rate_Type` | string | | Yes | Type of rate |

**Source Query:** `trf_FX_rates`
**Grain:** One row per currency per date per provider
**Row Estimate:** 1000+

---

### 3.5 Fact_Security_Deposit

**Description:** Security deposits for leases

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `Prop_Lease_Seq_Code` | string | FK | No | Foreign key to lease |
| `Deposit_Amount` | decimal | | No | Deposit amount |
| `From_Date` | date | | Yes | Start of deposit validity |
| `To_Date` | date | | Yes | End of deposit validity |

**Source Query:** `trf_Security_Deposit`
**Grain:** One row per deposit per lease
**Row Estimate:** 500-2000
**Hidden:** Yes

---

### 3.6 Fact_BankGuarantees

**Description:** Bank guarantees for leases

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `Prop_Lease_Seq_Code` | string | FK | No | Foreign key to lease |
| `Bank guarantee` | decimal | | No | Guarantee amount |
| `From_Date` | date | | Yes | Start of guarantee |
| `To_Date` | date | | Yes | Expiration date |
| `Issuing_Bank` | string | | Yes | Name of issuing bank |

**Source Query:** `trf_BankGuarantees`
**Grain:** One row per guarantee per lease
**Row Estimate:** 200-1000
**Hidden:** Yes

---

### 3.7 Fact_Free_Rents

**Description:** Free rent periods for leases

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `ItemId` | string | FK | No | Foreign key to Ref_Leases |
| `Prop_Lease_Seq_Code` | string | | No | Lease identifier |
| `Free_Rent_From` | date | | No | Start of free rent period |
| `Free_Rent_To` | date | | No | End of free rent period |
| `Free_Rent_Amount` | decimal | | Yes | Amount of rent waived |

**Source Query:** `trf_Free_Rents`
**Grain:** One row per free rent period per lease
**Row Estimate:** 500-2000

---

### 3.8 Fact_Unit_BuiltAreas

**Description:** Built areas per unit per period

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `Prop_Unit_Code` | string | FK | No | Foreign key to Ref_Units |
| `Date Start` | date | | No | Start of validity period |
| `Date End` | date | | No | End of validity period |
| `Built Area` | decimal | | Yes | Built area in square meters |

**Source Query:** `trf_BuiltSQFTs`
**Grain:** One row per unit per validity period
**Row Estimate:** 5000+
**Hidden:** Yes

---

### 3.9 Fact_UnitsXrefLeases

**Description:** Unit-lease cross-references with validity dates

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `ItemId` | string | FK | No | Foreign key to Ref_Leases |
| `Prop_Unit_Code` | string | FK | No | Foreign key to Ref_Units |
| `Unit_Start_Date` | date | | No | Start date of unit occupation |
| `Unit_End_Date` | date | | No | End date of unit occupation |
| `Amendment_sequence` | string | Calc | | Amendment sequence number |
| `Amendment_type` | string | Calc | | Type of amendment |

**Source Query:** `trf_UnitsXrefLeases`
**Grain:** One row per unit-lease combination per period
**Row Estimate:** 2000-10000
**Hidden:** Yes

---

### 3.10 Fact_Calendar

**Description:** Date dimension for time-based analysis (no direct relationships)

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `Date` | date | PK | No | Calendar date |
| `Date Selector` | string | Calc | | "Today" or dd/MM/yyyy format |

**Note:** This table has NO direct relationships. Date filtering uses TREATAS or FILTER patterns in DAX.

**Grain:** One row per date (15-year span)
**Row Estimate:** ~5500

---

### 3.11 Fact_Parking_rented

**Description:** Rented parking spaces per unit

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `ItemId` | string | FK | No | Foreign key to Ref_Leases |
| `Prop_Unit_Code` | string | FK | No | Foreign key to Ref_Units |
| `Nb_Parking` | decimal | | Yes | Number of rented parking spaces |
| `Lease_Move_In_Date` | date | Calc | | Move-in date from Ref_Leases |
| `Lease_Move_Out_Date` | date | Calc | | Move-out date from Ref_Leases |

**Source Query:** `trf_Parking_rented`
**Grain:** One row per parking assignment per lease
**Row Estimate:** 500-2000
**Hidden:** Yes

---

### 3.12 Fact_Deposit_Charges

**Description:** Deposit charge details for French leases

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `Prop_Lease_Seq_Code` | string | FK | No | Foreign key to lease |
| `Charge_Amount` | decimal | | No | Deposit charge amount |
| `Currency` | string | | No | Currency code |
| `FX_Rate` | decimal | Calc | | Exchange rate to EUR |
| `Lease_Code` | string | Calc | | Lease code |

**Source Query:** `trf_Deposit_Charges`
**Grain:** One row per deposit charge per lease
**Row Estimate:** 500-2000
**Hidden:** Yes

---

### 3.13 Fact_Unit_Move_out

**Description:** Unit move-out events for filtering active leases

| Column | Type | Key | Nullable | Description |
|--------|------|-----|----------|-------------|
| `ItemId` | string | FK | No | Foreign key to Ref_Leases |
| `Unit_Move_out_Date` | date | | No | Date of move-out |

**Source Query:** `trf_Unit_Move_out`
**Grain:** One row per move-out event
**Row Estimate:** 500-2000
**Hidden:** Yes

---

## 4. Relationships

```
┌─────────────────────┐
│ Ref_Legal_Entities  │
│  Legal entity Code  │◄──────────┐
└─────────────────────┘           │
                                  │ many-to-one
┌─────────────────────┐           │
│     Ref_Assets      │───────────┘
│     Asset Code      │◄──────────┐
└─────────────────────┘           │
                                  │ many-to-one
┌─────────────────────┐           │
│     Ref_Units       │───────────┘
│   Prop_Unit_Code    │◄──────────┐
└─────────────────────┘           │
                                  │ many-to-one
┌─────────────────────┐           │
│     Ref_Leases      │───────────┘
│       ItemId        │◄──────────┬──────────────┐
└─────────────────────┘           │              │
                                  │ many-to-one  │ many-to-one
                                  │ (both dir)   │
┌─────────────────────┐           │ ┌────────────┴────────────┐
│ Fact_Lease_Schedule │───────────┘ │    Fact_Free_Rents      │
└─────────────────────┘             └─────────────────────────┘
```

| Relationship | From Table | To Table | Cardinality | Cross Filter |
|--------------|------------|----------|-------------|--------------|
| Legal Entity to Assets | Ref_Assets | Ref_Legal_Entities | Many-to-One | Single |
| Assets to Units | Ref_Units | Ref_Assets | Many-to-One | Single |
| Units to Leases | Ref_Leases | Ref_Units | Many-to-One | Single |
| Leases to Schedule | Fact_Lease_Schedule | Ref_Leases | Many-to-One | **Both** |
| Leases to Free Rents | Fact_Free_Rents | Ref_Leases | Many-to-One | Single |

---

## 5. Measures

### 5.1 Context Helper Measures

| Measure | Description |
|---------|-------------|
| `_ctx_Date` | Returns selected date from slicer or TODAY() |
| `_ctx_ItemId` | Returns current ItemId from filter context |
| `_ctx_Prop_Lease_Seq` | Returns current Prop_Lease_Seq_Code |
| `_ctx_IsVacancy` | Returns TRUE if current lease is vacancy |

### 5.2 Area Measures

| Index | Measure | Unit | Description |
|-------|---------|------|-------------|
| 2 | `Rentable area (sqm)` | sqm | Total rentable area in square meters |
| 3 | `Nb Parking (u)` | units | Number of parking spaces |
| 53 | `Built Area (sqm)` | sqm | Total built area in square meters |

### 5.3 Rent Measures

| Index | Measure | Unit | Description |
|-------|---------|------|-------------|
| 4 | `Rent (EUR/month)` | EUR/month | Monthly rent |
| 6 | `Service Charges (EUR/month)` | EUR/month | Monthly service charges |
| 10 | `Annual Rent (EUR/year)` | EUR/year | Total annual rent in EUR |
| 11 | `Annual Rent (EUR/sqm/year)` | EUR/sqm/year | Annual rent per square meter |
| 12 | `Annual Service Charges (EUR/year)` | EUR/year | Total annual service charges |
| 13 | `Annual Service Charges (EUR/sqm/year)` | EUR/sqm/year | Service charges per square meter |
| 14 | `Annual Gross Rent (EUR/year)` | EUR/year | Gross rent (rent + charges) |
| 15 | `Annual Gross Rent (EUR/sqm/year)` | EUR/sqm/year | Gross rent per square meter |
| 45 | `Invoice Frequency` | - | Billing frequency |

### 5.4 Indexation Measures

| Index | Measure | Description |
|-------|---------|-------------|
| 22 | `CPI Index` | Indexation index code |
| 23 | `Last Index Value` | Last applied index value |
| 25 | `Rent before last indexation (EUR/year)` | Annual rent before last indexation |
| 26 | `Last indexation date` | Date of last indexation |
| 28 | `Last rent increase (EUR/year)` | Last rent increase amount |
| 29 | `Next Indexation date` | Date of next indexation |
| 30 | `Next Indexation month` | Month of next indexation |
| 47 | `Index Method` | Indexation calculation method |
| 50 | `CPI Index Name` | Full name of indexation index |

### 5.5 Options Measures

| Index | Measure | Description |
|-------|---------|-------------|
| 31 | `Next Break Option Date` | Next break option date |
| 32 | `Remaining duration until break` | Days until next break option |
| 33 | `Remaining duration until end` | Days until lease end |
| 34 | `Option Type` | Type of option |
| 35 | `Option Initiator` | Who can exercise option |
| 36 | `Option Renewal Type` | Type of renewal |
| 37 | `Option Notice Date` | Notice deadline |
| 38 | `Option Expiration Date` | Option expiration date |

### 5.6 Guarantee Measures

| Index | Measure | Unit | Description |
|-------|---------|------|-------------|
| 41 | `Deposit amount (EUR)` | EUR | Security deposit amount |
| 42 | `Bank guarantee (EUR)` | EUR | Bank guarantee amount |
| 43 | `Bank guarantee Expiration date` | - | Guarantee expiration date |
| 44 | `Issuing Bank` | - | Name of issuing bank |

### 5.7 WALT/WALB Measures

| Index | Measure | Unit | Description |
|-------|---------|------|-------------|
| 39 | `Compound WALB` | years | Weighted average lease to break |
| 40 | `Compound WALT` | years | Weighted average lease term |

### 5.8 Metadata Measures

| Index | Measure | Description |
|-------|---------|-------------|
| 51 | `Lease Start Date` | Effective lease start date |
| 52 | `Lease Term` | Lease duration or 'Tacit renewal' |

---

## 6. Key Identifiers

| Identifier | Format | Example | Used In |
|------------|--------|---------|---------|
| `ItemId` | AssetCode_LeaseCode_Sequence_UnitCode | `dekor001_T12345_1_UNIT01` | Ref_Leases, Fact_Lease_Schedule, Fact_Free_Rents |
| `Prop_Lease_Seq_Code` | AssetCode_LeaseCode_Sequence | `dekor001_T12345_1` | Ref_Leases, Fact_Lease_Schedule, Fact_Lease_Options, Fact_Security_Deposit, Fact_BankGuarantees |
| `Prop_Unit_Code` | AssetCode_UnitCode | `dekor001_UNIT01` | Ref_Units, Ref_Leases, Fact_Unit_Areas, Fact_Parking_rented |

---

*Generated from schema/data_dictionary.yaml*
*Last updated: January 15, 2026*
