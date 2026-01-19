# Business Rules - Tenancy Schedule (État Locatif)

> [Version Francaise](REGLES_METIER.md) | English Version

This document describes the calculation rules and business logic implemented in the Power BI model.

**Related Documentation:**
- [Power Query ETL](../etl/POWER_QUERY.md) - Data transformation logic
- [Error Monitoring](../quality/ERROR_MONITORING.md) - Quality checks and error handling

---

## Table of Contents

1. [Active Lease Selection](#1-active-lease-selection)
2. [Rent Calculations](#2-rent-calculations)
3. [Vacancy Management](#3-vacancy-management)
4. [Lease Term and Tacit Renewal](#4-lease-term-and-tacit-renewal)
5. [Rent Indexation](#5-rent-indexation)
6. [Lease Options](#6-lease-options)
7. [WALT and WALB](#7-walt-and-walb)
8. [Guarantees and Deposits](#8-guarantees-and-deposits)
9. [Currency Conversion](#9-currency-conversion)
10. [Free Rent and Step Rent](#10-free-rent-and-step-rent)

---

## 1. Active Lease Selection

### Measure: `Is_Selected_lease_measure`

A lease is considered **active** at a given date if:

```
Active Lease =
    (Lease in schedule at date OR Parking rented at date OR Future move-in)
    AND NOT (Unit move-out in past)
    AND NOT (Lease move-out in past)
    AND NOT (Asset sold)
```

### Detailed Criteria

| Criterion | Condition |
|-----------|-----------|
| **Active schedule** | `Unit_Start_Date <= Date` AND `Unit_End_Date >= Date` |
| **Unit move-out** | `Unit_Move_out_Date < Date` → Excluded |
| **Lease move-out** | `Lease_Move_Out_Date <= Date` → Excluded |
| **Asset disposal** | `Date >= Disposition_Asset_Date` → Excluded |
| **Future move-in** | `Lease_Move_In_Date <= Date` AND `Lease_Start_Date_Amendment >= Date` → Included |

### Amendment Handling

When multiple amendments exist for the same lease/unit, only the amendment with the **maximum sequence** is retained:

```
MaxAmendSeq = MAX(Amendment_sequence)
    WHERE Lease_Code & Prop_Unit_Code = Current
```

---

## 2. Rent Calculations

### 2.1 Annual Rent

**Measure:** `Annual Rent (€/year)`

```
Annual Rent =
    SUM(
        Fact_Lease_Schedule[Annual_Amount_cur] × Fact_Lease_Schedule[FX_Rate]
    )
    WHERE Charge_Type = "Rent Charges"
    AND line active at date
```

### 2.2 Annual Service Charges

**Measure:** `Annual Service Charges (€/year)`

```
Annual Service Charges =
    SUM(
        Fact_Lease_Schedule[Annual_Amount_cur] × Fact_Lease_Schedule[FX_Rate]
    )
    WHERE Charge_Type = "Service Charges"
    AND line active at date
```

### 2.3 Gross Rent

**Measure:** `Annual Gross Rent (€/year)`

```
Gross Rent = Annual Rent + Annual Service Charges
```

### 2.4 Monthly Rent

```
Monthly Rent = Annual Rent / 12
Monthly Service Charges = Annual Service Charges / 12
```

### 2.5 Rent per Square Meter

```
Rent €/sqm/year = Annual Rent / Rentable Area
Rent €/sqm/month = Monthly Rent / Rentable Area
```

**Note:** If no area (parking only), division by number of parking spaces.

### 2.6 Scheduled vs Future Lines

The model distinguishes two types of lines:

| Type | Condition |
|------|-----------|
| **Scheduled** | `Rent_Increase_Start_Date <= Date` AND `Rent_Increase_End_Date >= Date` |
| **Future** | `Lease_Move_In_Date <= Date` AND `Rent_Increase_Start_Date > Date` AND not already in Scheduled |

Both are summed to get the total rent.

---

## 3. Vacancy Management

### Definition

A unit is **vacant** if:

```
Vacancy = Unit available (in Fact_Unit_Areas)
          AND NOT rented (not in active Fact_UnitsXrefLeases)
          AND NOT parking rented (not in active Fact_Parking_rented)
```

### Identification

Vacancy leases are identified by:
- `ItemId` contains "VACANCY"
- `Lease Name` = "VACANCY"

### Parking Vacancy Calculation

```
Vacant Parking = Total Parking (Fact_Unit_Areas) - Rented Parking (Fact_Parking_rented)
```

A vacancy parking ItemId is displayed if:
- `Nb_Parking_All > Nb_Parking_Rented`
- AND `ItemId` contains "VACANCY"

---

## 4. Lease Term and Tacit Renewal

### 4.1 Lease Start Date

**Measure:** `Lease Start Date`

```
Start Date =
    IF exists Renewal (Amendment Type = "Renewal") with Start_Date <= Date
        THEN MAX(Lease_Start_Date_Amendment) of Renewal
    ELSE MIN(Lease_Start_Date_Amendment) of Original Lease
```

### 4.2 Lease Term

**Measure:** `Lease Term`

```
IF Lease_End_Date is empty AND Lease_Code ≠ "VACANCY"
    THEN "Tacit renewal"
ELSE
    Duration = DATEDIFF(Lease_Start_Date, Lease_End_Date + 1, MONTH)
    Years = QUOTIENT(Duration, 12)
    Months = MOD(Duration, 12)
    Format: "X years Y months"
```

### 4.3 Tacit Renewal (France)

In France, some commercial leases have **tacit renewal**:
- No defined end date
- Lease automatically renews
- Displayed as "Tacit renewal" in Lease Term

---

## 5. Rent Indexation

### 5.1 Supported Indices

| Code | Name | Country |
|------|------|---------|
| ILC | Indice des Loyers Commerciaux | France |
| ILAT | Indice des Loyers des Activités Tertiaires | France |
| ICC | Indice du Coût de la Construction | France |
| IPC/CPI | Consumer Price Index | Multi |

### 5.2 Indexation Information

**Measures:**

| Measure | Description |
|---------|-------------|
| `CPI Index` | Index code (ILC, ILAT, etc.) |
| `CPI Index Name` | Full index name |
| `Index Method` | Calculation method |
| `Last Index Value` | Last applied index value |
| `Last indexation date` | Date of last indexation |
| `Next Indexation date` | Date of next indexation |
| `Next Indexation month` | Month of next indexation |

### 5.3 Selection Logic

For a given lease, the displayed indexation is:

```
IF exists future indexation (Next_Indexation_date >= Date)
    THEN take the closest in the future
ELSE
    take the most recent in the past
```

---

## 6. Lease Options

### 6.1 Option Types

| Type | Description |
|------|-------------|
| **Break Option** | Early termination option |
| **Renewal Option** | Renewal option |
| **Purchase Option** | Purchase option |

### 6.2 Measures

| Measure | Description |
|---------|-------------|
| `Next Break Option Date` | Next option date (MIN of future options) |
| `Option Type` | Option type |
| `Option Initiator` | Who can exercise (Tenant/Landlord/Both) |
| `Option Renewal Type` | Renewal type |
| `Option Notice Date` | Notice deadline |
| `Option Expiration Date` | Option expiration date |

### 6.3 Remaining Durations

```
Remaining duration until break = DATEDIFF(Date, Next_Break_Option_Date, DAY)
Remaining duration until end = DATEDIFF(Date, Lease_End_Date or Lease_Move_Out_Date, DAY)
```

---

## 7. WALT and WALB

### 7.1 Definitions

| Metric | Meaning | Calculation |
|--------|---------|-------------|
| **WALT** | Weighted Average Lease Term | Weighted average duration until lease end |
| **WALB** | Weighted Average Lease to Break | Weighted average duration until break option |

### 7.2 Formulas

**Compound WALT:**
```
WALT = (Remaining_duration_until_end / 360) × Rent_Ratio
```

**Compound WALB:**
```
WALB = (Remaining_duration_until_break / 360) × Rent_Ratio
```

Where:
```
Rent_Ratio = Annual_Rent_ItemId / Annual_Rent_Lease
```

### 7.3 Aggregation

To get portfolio WALT/WALB:
```
WALT_Portfolio = SUM(Compound_WALT of each lease)
WALB_Portfolio = SUM(Compound_WALB of each lease)
```

**Note:** Vacancy leases (VACANCY) are excluded from calculation.

---

## 8. Guarantees and Deposits

### 8.1 Security Deposit

**Measure:** `Deposit amount (€)`

Data sources:
1. `Fact_Deposit_Charges` (France) - Type "Deposit Charges"
2. `Fact_Security_Deposit` (Other countries)
3. `Fact_Deposit_Charges` - Type "Cautions Charges"

```
Deposit = (Deposit_France OR Deposit_Other + Cautions) × Rent_Ratio_per_lease
```

### 8.2 Bank Guarantee

**Measure:** `Bank guarantee (€)`

```
Guarantee = SUM(Fact_BankGuarantees[Bank guarantee] × FX_Rate) × Rent_Ratio
    WHERE From_Date <= Date AND To_Date >= Date
```

### 8.3 Additional Information

| Measure | Description |
|---------|-------------|
| `Bank guarantee Expiration date` | Guarantee expiration date |
| `Issuing Bank` | Issuing bank |

---

## 9. Currency Conversion

### 9.1 Base Currency

All monetary values are converted to **EUR**.

### 9.2 Exchange Rate (FX_Rate)

**Calculated columns in:**
- `Fact_Lease_Schedule[FX_Rate]`
- `Fact_Free_Rents[FX_Rate]`
- `Fact_Deposit_Charges[FX_Rate]`

### 9.3 FX_Rate Algorithm

The FX_Rate calculation follows this algorithm:

```
Step 1: IF currency = "eur" THEN return 1
        (No conversion needed for EUR)

Step 2: Filter Fact_FX_rates by:
        - From_Currency = current currency
        - Provider_Name = Rate_provider (if specified)
        - Rate_Type = Rate_Type (if specified)

Step 3: Find most recent rate WITHIN the charge period:
        - FX_Date >= Rent_Increase_Start_Date
        - FX_Date <= Rent_Increase_End_Date
        - Take MAX(FX_Date) from this filtered set

Step 4: If no rate found in period, use FALLBACK:
        - Take the latest available rate (MAX FX_Date overall)

Step 5: Return the FX_Rate for the selected date
```

### 9.4 Rate Selection Priority

| Priority | Condition | Action |
|----------|-----------|--------|
| 1 | Currency = EUR | Return 1 |
| 2 | Rate exists in period | Use most recent rate in period |
| 3 | No rate in period | Use latest available rate |
| 4 | No rate found | Return BLANK (error condition) |

### 9.5 Supported Currencies

| Code | Currency |
|------|----------|
| EUR | Euro |
| GBP | British Pound |
| CHF | Swiss Franc |
| USD | US Dollar |

### 9.6 FX Rate Source

Exchange rates are sourced from `Fact_FX_rates` table with columns:
- `From_Currency` - Source currency code
- `To_Currency` - Always "eur"
- `FX_Date` - Rate date
- `FX_Rate` - Exchange rate value
- `Provider_Name` - Rate provider (optional filter)
- `Rate_Type` - Rate type (optional filter)

---

## 10. Free Rent and Step Rent

### 10.1 Free Rent

**Measure:** `_Free_Rent_measures`

Periods during which the tenant does not pay rent.

| Data | Description |
|------|-------------|
| `Free Rent From` | Free rent start date |
| `Free Rent To` | Free rent end date |
| `Free Rent Amount` | Free rent amount (€) |

**Display:** Up to 3 free rent periods per lease (Free_Rent_1, Free_Rent_2, Free_Rent_3).

### 10.2 Step Rent

**Measure:** `_Step_Rent_measures`

Scheduled rent increases (excluding indexation).

| Data | Description |
|------|-------------|
| `Step Rent From` | Step rent start date |
| `Step Rent To` | Step rent end date |
| `Step Rent Amount` | Step rent amount (€/year) |

**Logic:**
```
Future Steps = Lines WHERE
    Rent_Increase_Start_Date > Active_period_end_date
    AND Rent_Indexation_Increase = BLANK (no indexation)
    AND Charge_Type = "Rent Charges"
```

**Display:** Up to 3 steps per lease (Step_Rent_1, Step_Rent_2, Step_Rent_3).

---

## Appendix: Glossary

| Term | Definition |
|------|------------|
| **ItemId** | Unique identifier: `AssetCode_LeaseCode_UnitCode` |
| **Prop_Lease_Seq_Code** | Code: `PropertyCode_LeaseCode_AmendmentSequence` |
| **Prop_Unit_Code** | Code: `PropertyCode_UnitCode` |
| **Amendment** | Lease amendment (Original, Renewal, Modification) |
| **Move-in** | Tenant entry date |
| **Move-out** | Tenant exit date |
| **Rent Charges** | Base rent |
| **Service Charges** | Operating expenses |
| **Tacit Renewal** | Automatic lease renewal |

---

## Appendix: Decision Flowchart - Active Lease

```
                    ┌─────────────────┐
                    │ Candidate Lease │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │ Asset sold?     │
                    └────────┬────────┘
                        YES  │  NO
                    ┌────────┴────────┐
                    │                 │
              ┌─────▼─────┐   ┌───────▼───────┐
              │ EXCLUDED  │   │ Move-out      │
              └───────────┘   │ completed?    │
                              └───────┬───────┘
                                  YES │  NO
                              ┌───────┴───────┐
                              │               │
                        ┌─────▼─────┐ ┌───────▼───────┐
                        │ EXCLUDED  │ │ In            │
                        └───────────┘ │ schedule?     │
                                      └───────┬───────┘
                                          YES │  NO
                                      ┌───────┴───────┐
                                      │               │
                                ┌─────▼─────┐ ┌───────▼───────┐
                                │ INCLUDED  │ │ Future        │
                                └───────────┘ │ move-in?      │
                                              └───────┬───────┘
                                                  YES │  NO
                                              ┌───────┴───────┐
                                              │               │
                                        ┌─────▼─────┐ ┌───────▼───────┐
                                        │ INCLUDED  │ │ Parking       │
                                        └───────────┘ │ rented?       │
                                                      └───────┬───────┘
                                                          YES │  NO
                                                      ┌───────┴───────┐
                                                      │               │
                                                ┌─────▼─────┐ ┌───────▼───────┐
                                                │ INCLUDED  │ │   EXCLUDED    │
                                                └───────────┘ └───────────────┘
```

---

*Document created on January 14, 2026*
*Last updated: January 14, 2026*
