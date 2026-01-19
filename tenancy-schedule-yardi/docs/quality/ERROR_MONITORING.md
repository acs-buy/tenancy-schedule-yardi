# Error Monitoring - Tenancy Schedule (État Locatif)

> [Version Francaise](SURVEILLANCE_ERREURS.md) | English Version

This document describes the system for monitoring loading errors and data quality.

**Related Documentation:**
- [Power Query ETL](../etl/POWER_QUERY.md) - Data transformation logic
- [Business Rules](../business-rules/BUSINESS_RULES.md) - Calculation rules and business logic

---

## 1. Tables with Identified Exceptions

### 1.1 Power Query Queries (expressions.tmdl)

| Query | Group | Description | Probable Cause |
|-------|-------|-------------|----------------|
| `trf_Options` | Transform/05-Other queries | Lease options | Missing data in source |
| `trf_ChargeSchedule_Final` | Transform/4-5-Calculate final Charges | Final schedule | Calculation or join error |
| `trf_Service_Charges_Unique_Units` | Transform/4-3-Get data of Units | Charges per unit | Units without match |
| `trf_Charges_perUnit` | Transform/4-3-Get data of Units | Aggregated charges | Aggregation error |
| `trf_ChargeSchedule_Charges` | Transform/4-1-Transform fact tables | Transformed charges | Type conversion |

### 1.2 Model Tables

| Table | Description | Impact | Priority |
|-------|-------------|--------|----------|
| **Ref_Leases** | Leases | Critical - Affects all calculations | 🔴 High |
| **Fact_Lease_Schedule** | Rent schedule | Critical - Rent calculations | 🔴 High |
| **Fact_FX_rates** | Exchange rates | Critical - Currency conversion | 🔴 High |
| **Fact_Unit_Areas** | Areas per unit | High - Per sqm calculations | 🟡 Medium |
| **Fact_UnitsXrefLeases** | Unit-lease links | High - Lease selection | 🟡 Medium |
| **Fact_Lease_Options** | Lease options | Medium - WALB/Break dates | 🟡 Medium |
| **Fact_Free_Rents** | Free rent periods | Medium - Free rent export | 🟡 Medium |
| **Fact_Parking_rented** | Parking spaces | Medium - Parking counts | 🟡 Medium |
| **Fact_Unit_Move_out** | Move-out events | Medium - Lease filtering | 🟡 Medium |
| **Fact_Calendar** | Date dimension | Medium - Time filtering | 🟡 Medium |
| **Fact_Unit_BuiltAreas** | Built areas | Low - Built area metrics | 🟢 Low |
| **Fact_BankGuarantees** | Bank guarantees | Low - Guarantees | 🟢 Low |
| **Fact_Security_Deposit** | Security deposits | Low - Deposits | 🟢 Low |
| **Fact_Deposit_Charges** | Deposit charges | Low - France deposits | 🟢 Low |

---

## 2. Verification Procedure

### 2.1 After Each Refresh

1. **Open DAX Studio** and connect to the model
2. **Execute** `DAXQueries/Data_Quality_Check.dax`
3. **Check** the results:
   - ✅ `OK`: No action required
   - ⚠️ `WARNING`: Monitor
   - ❌ `ERROR`: Corrective action needed

### 2.2 Checks Performed

| Category | Check | Threshold | Action if Failed |
|----------|-------|-----------|------------------|
| **ROW COUNTS** | Tables not empty | > 0 | Check source |
| **NULL VALUES** | Primary keys not null | = 0 | Fix data |
| **DATE CHECKS** | Consistent dates | = 0 | Check leases |
| **DUPLICATES** | No duplicate ItemId | = 0 | Deduplicate |
| **ORPHAN RECORDS** | Referential integrity | = 0 | Check joins |
| **CURRENCY** | FX rates present | = 0 | Update FX_rates |

---

## 3. ETL Quality Checks (Power Query)

### 3.1 Overview

The `ETL_Quality_Checks` expression in Power Query performs automated data validation during each refresh. It produces a summary table with all check results.

**Location:** `expressions.tmdl` → Query Group: `Load/Error checks`

### 3.2 Checks Implemented

| # | Category | Check Name | Table | Threshold | Status if Failed |
|---|----------|------------|-------|-----------|------------------|
| 1 | DUPLICATES | Duplicate ItemId in Leases | trf_Leases | = 0 | ERROR |
| 2 | DATE CONSISTENCY | Lease Start > End Date | trf_Leases | = 0 | ERROR |
| 3 | DATE CONSISTENCY | Charge Start > End Date | trf_ChargeSchedule_Final | = 0 | ERROR |
| 4 | CURRENCY | Missing FX Rates | trf_FX_rates | = 0 | ERROR |
| 5 | NULL VALUES | Null ItemId | trf_Leases | = 0 | ERROR |
| 6 | NULL VALUES | Null Lease Code | trf_Leases | = 0 | ERROR |
| 7 | ORPHAN RECORDS | Charges without Lease | trf_ChargeSchedule_Final | = 0 | WARNING |
| 8 | ROW COUNTS | Leases Table Not Empty | trf_Leases | > 0 | ERROR |

### 3.3 Output Table Structure

| Column | Type | Description |
|--------|------|-------------|
| Category | text | Check category (DUPLICATES, DATE CONSISTENCY, etc.) |
| Check_Name | text | Descriptive name of the check |
| Table_Name | text | Table being validated |
| Error_Count | number | Number of errors found |
| Status | text | OK, WARNING, or ERROR |
| Threshold | text | Expected value for success |

### 3.4 How to Use

1. **During Development**: Load the `ETL_Quality_Checks` query in Power Query to see results
2. **After Refresh**: Check the output table for any ERROR or WARNING statuses
3. **Troubleshooting**: Filter by Status = "ERROR" to identify issues requiring action

### 3.5 Adding New Checks

To add a new check, follow this pattern in `ETL_Quality_Checks`:

```m
// ----- CHECK N: Description -----
CheckN_Source = SourceTable,
CheckN_Filtered = Table.SelectRows(CheckN_Source, each [Condition]),
CheckN_Count = Table.RowCount(CheckN_Filtered),
CheckN_Result = [
    Category = "CATEGORY_NAME",
    Check_Name = "Check Description",
    Table_Name = "table_name",
    Error_Count = CheckN_Count,
    Status = if CheckN_Count = 0 then "OK" else "ERROR",
    Threshold = "= 0"
],
```

Then add `CheckN_Result` to the `AllResults` list.

---

## 4. Common Exception Causes

### 4.1 Missing Source Data

```
Symptom: Empty or partially loaded table
Cause: Dataflow not refreshed or data deleted in Yardi
Solution: Check Fabric Dataflow and Yardi source
```

### 4.2 Type Conversion Errors

```
Symptom: PBI_ResultType = Exception on a table
Cause: Invalid date or number format
Solution: Add Table.TransformColumnTypes with error handling
```

### 4.3 Failed Joins

```
Symptom: Missing rows after join
Cause: Non-matching keys (spaces, case)
Solution: Apply Text.Trim and Text.Upper before join
```

### 4.4 Missing Exchange Rates

```
Symptom: FX_Rate = null for non-EUR currencies
Cause: Period not covered in Fact_FX_rates
Solution: Extend rate periods or add a default rate
```

---

## 5. Error Resolution

### 5.1 Ref_Leases - Exception

**Checks:**
```m
// In Power Query, add after the main join:
#"Error Check" = Table.RowCount(Table.SelectRowsWithErrors(#"Previous Step")),
#"Log Errors" = if #"Error Check" > 0
    then error "Ref_Leases: " & Text.From(#"Error Check") & " rows with errors"
    else #"Previous Step"
```

**Corrective Actions:**
1. Check `stg_CommLeases` for missing data
2. Check joins with `trf_Assets` and `trf_Units`
3. Verify type conversions on date columns

### 5.2 Fact_Lease_Schedule - Exception

**Checks:**
1. Verify `FX_Rate` calculation
2. Check `Rent_Increase_Start_Date` and `Rent_Increase_End_Date` dates
3. Ensure all currencies have an exchange rate

**Diagnostic Code:**
```dax
// Rows with potential errors
EVALUATE
FILTER(
    Fact_Lease_Schedule,
    ISBLANK([FX_Rate]) || [Rent_Increase_Start_Date] > [Rent_Increase_End_Date]
)
```

### 5.3 Fact_Unit_Areas - Exception

**Checks:**
1. Verify `Prop_Unit_Code` format and matching
2. Check validity dates
3. Ensure `Contracted Area` is numeric

### 5.4 Fact_FX_rates - Exception

**Checks:**
1. Verify all non-EUR currencies have rates
2. Check date coverage (no gaps in rate periods)
3. Ensure rate values are positive

**Diagnostic Code:**
```dax
// Missing currency rates
EVALUATE
VAR NonEURCurrencies = DISTINCT(SELECTCOLUMNS(Fact_Lease_Schedule, "Currency", [Currency]))
VAR FXCurrencies = DISTINCT(SELECTCOLUMNS(Fact_FX_rates, "Currency", [From_Currency]))
RETURN
EXCEPT(NonEURCurrencies, FXCurrencies)
```

### 5.5 Fact_Free_Rents - Exception

**Checks:**
1. Verify `ItemId` matches existing leases
2. Check date periods are valid (From <= To)
3. Ensure amounts are not negative

### 5.6 Fact_UnitsXrefLeases - Exception

**Checks:**
1. Verify `Unit_Start_Date` <= `Unit_End_Date`
2. Check `ItemId` format consistency
3. Ensure no orphan records (all ItemIds exist in Ref_Leases)

**Diagnostic Code:**
```dax
// Orphan unit-lease links
EVALUATE
FILTER(
    Fact_UnitsXrefLeases,
    NOT [ItemId] IN VALUES(Ref_Leases[ItemId])
)
```

---

## 6. Monitoring Dashboard

### 6.1 Key Metrics to Track

| Metric | Formula | Alert Threshold |
|--------|---------|-----------------|
| Active leases count | `[Active Leases]` | Variation > 10% |
| Total rent | `SUM([Annual Rent])` | Variation > 5% |
| Vacancy rate | `[Vacancy] / [Total Units]` | > 20% |
| Data errors | `[Error Count]` | > 0 |

### 6.2 Check Frequency

| Check | Frequency | Responsible |
|-------|-----------|-------------|
| Data Quality Check | Each refresh | Data Analyst |
| Totals comparison | Weekly | Data Analyst |
| Full audit | Monthly | Data Engineer |

---

## 7. Regression Testing

Regression testing compares key metrics between refreshes to detect unexpected changes that may indicate data issues.

### 7.1 Overview

| File | Purpose |
|------|---------|
| `Regression_Test_Baseline.dax` | Captures current metrics as a baseline snapshot |
| `Regression_Test_Compare.dax` | Compares current metrics against baseline |

### 7.2 Workflow

#### Initial Setup (one-time)

1. After a known-good refresh, execute `Regression_Test_Baseline.dax` in DAX Studio
2. Copy the `NumericValue` column values
3. Update the `_BL_*` variables in `Regression_Test_Compare.dax`
4. Commit the updated baseline

#### After Each Refresh

1. Execute `Regression_Test_Compare.dax` in DAX Studio
2. Review the results sorted by Status (REGRESSION first)
3. Take appropriate action based on status

### 7.3 Status Interpretation

| Status | Meaning | Action |
|--------|---------|--------|
| `OK` | Change within acceptable threshold | No action needed |
| `WARNING` | Moderate change detected | Investigate if unexpected |
| `REGRESSION` | Large change detected | Investigate immediately |
| `NO_BASELINE` | Baseline value is 0 | Capture baseline first |

### 7.4 Thresholds

| Metric Type | Warning Threshold | Regression Threshold |
|-------------|-------------------|----------------------|
| **Row Counts** | ±5% | ±20% |
| **Financial Totals** | ±1% | ±5% |
| **Area Totals** | ±2% | ±10% |

### 7.5 Metrics Tracked

| Category | Metrics |
|----------|---------|
| **ROW_COUNT_DIM** | Ref_Leases, Ref_Assets, Ref_Units, Ref_Legal_Entities, Ref_Valuators |
| **ROW_COUNT_FACT** | Fact_Lease_Schedule, Fact_Unit_Areas, Fact_Lease_Options, etc. |
| **ACTIVE_RECORDS** | Active_Leases, Vacancy_Records |
| **FINANCIAL** | Total_Annual_Rent_EUR, Total_Service_Charges_EUR, Total_Gross_Rent_EUR |
| **AREA** | Total_Rentable_Area_sqm, Total_Built_Area_sqm, Total_Parking_Units |
| **BY_COUNTRY** | Leases_France, Leases_Germany, Leases_Luxembourg, Leases_Spain |

### 7.6 Example Output

```
| Category    | Metric               | Current  | Baseline | Change | Pct_Change | Status     |
|-------------|---------------------|----------|----------|--------|------------|------------|
| FINANCIAL   | Total_Annual_Rent   | 45,500   | 45,000   | +500   | +1.1%      | WARNING    |
| ROW_COUNT   | Ref_Leases          | 1,250    | 1,200    | +50    | +4.2%      | OK         |
| BY_COUNTRY  | Leases_France       | 800      | 950      | -150   | -15.8%     | WARNING    |
```

### 7.7 When to Update Baseline

Update the baseline after:
- Intentional data changes (new assets, bulk lease updates)
- Schema changes affecting row counts
- Currency rate updates affecting financial totals
- Any verified change that should become the new reference

**Important:** Always commit baseline updates with a descriptive message explaining why the baseline changed.

---

## 8. Contacts and Escalation

| Level | Error Type | Contact |
|-------|------------|---------|
| 1 | Missing data | Data Analyst |
| 2 | Transformation error | Data Engineer |
| 3 | Yardi source issue | Yardi Admin |
| 4 | Fabric infrastructure | Fabric Admin |

---

## 9. Incident History

| Date | Table | Description | Resolution |
|------|-------|-------------|------------|
| _To be completed_ | | | |

---

*Document created on January 14, 2026*
*Last updated: January 15, 2026*
