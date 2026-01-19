# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

*Last updated: January 15, 2026*

## Project Overview

This is a **Power BI Project (PBIP)** for a Tenancy Schedule (État Locatif) report. It uses the PBIP format introduced by Microsoft Fabric, which stores Power BI artifacts as human-readable files suitable for version control.

The report transforms data from Yardi (a property management system) into a commercial real estate tenancy schedule (état locatif), supporting multi-currency conversions (EUR base) and multi-country leases (France, Germany, Luxembourg, Spain).

---

## Quick Reference

### Common MCP Commands

| Task | Command |
|------|---------|
| **Connect to model** | `mcp__powerbi-desktop__manage_model_connection(operation: "list")` then `select` with model_id |
| **Test a measure** | `mcp__powerbi-desktop__run_dax(query: "EVALUATE ROW(\"Test\", [MeasureName])")` |
| **List all measures** | `mcp__powerbi-desktop__list_objects(type: "measures")` |
| **List table measures** | `mcp__powerbi-desktop__list_objects(type: "measures", table: "TableName")` |
| **Preview table data** | `mcp__powerbi-desktop__analyze_table(operation: "preview", table: "TableName")` |
| **Describe table** | `mcp__powerbi-desktop__analyze_table(operation: "describe", table: "TableName")` |
| **Column stats** | `mcp__powerbi-desktop__analyze_table(operation: "column_stats", table: "TableName", column: "ColName")` |
| **Search model** | `mcp__powerbi-desktop__search_model(query: "pattern*", mode: "name")` |
| **Validate DAX** | `mcp__powerbi-modeling-mcp__dax_query_operations(request: {operation: "Validate", query: "..."})` |
| **Create measure** | `mcp__powerbi-modeling-mcp__measure_operations(request: {operation: "Create", ...})` |

### Files by Task

| I need to... | Edit this file |
|--------------|----------------|
| Add/modify a measure | `Tenancy Schedule.SemanticModel/definition/tables/<TableName>.tmdl` |
| Add/modify Power Query | `Tenancy Schedule.SemanticModel/definition/expressions.tmdl` |
| Add/change relationship | `Tenancy Schedule.SemanticModel/definition/relationships.tmdl` |
| Update parameter mapping | `expressions.tmdl` (search `Param_*`) |
| Change model settings | `Tenancy Schedule.SemanticModel/definition/model.tmdl` |
| Modify report visuals | `Tenancy Schedule.Report/definition/pages/*.json` |

### TMDL Syntax Quick Reference

```tmdl
/// Measure definition
measure MeasureName = <DAX expression>
	formatString: "#,##0.00"
	lineageTag: {xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx}

/// Calculated column
column ColumnName = <DAX expression>
	dataType: string
	lineageTag: {xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx}
```

**Important TMDL rules:**
- Use **tabs** for indentation (not spaces)
- `lineageTag` is required for all new elements - generate a GUID
- Column `dataType` is required: `string`, `int64`, `double`, `dateTime`, `boolean`, `decimal`
- Use `///` for description comments that appear in Power BI

---

## Project Structure

See [README.md](README.md) for full project structure. Key locations:

| Purpose | Path |
|---------|------|
| **Project entry point** | `Tenancy Schedule.pbip` |
| **Semantic model** | `Tenancy Schedule.SemanticModel/definition/` |
| **Table definitions** | `...definition/tables/*.tmdl` |
| **Power Query** | `...definition/expressions.tmdl` |
| **Relationships** | `...definition/relationships.tmdl` |
| **DAX export queries** | `...SemanticModel/DAXQueries/*.dax` |
| **Report pages** | `Tenancy Schedule.Report/definition/pages/` |
| **Documentation** | `docs/` (EN/FR versions available) |

---

## Data Model Architecture

### ETL Pipeline Overview

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Yardi         │     │   Fabric        │     │   Power Query   │     │   Semantic      │
│   (Source)      │ ──► │   Dataflow      │ ──► │   Transform     │ ──► │   Model         │
│                 │     │   (stg_*)       │     │   (trf_*)       │     │   (Fact_/Ref_)  │
└─────────────────┘     └─────────────────┘     └─────────────────┘     └─────────────────┘
```

### ETL Layers (Power Query M)

| Layer | Prefix | Purpose | Documentation |
|-------|--------|---------|---------------|
| **Parameters** | `p_*`, `Param_*` | Configuration, mappings, functions | [POWER_QUERY.md](docs/etl/POWER_QUERY.md) |
| **Staging** | `stg_*` | Raw data extraction from Yardi | [POWER_QUERY.md](docs/etl/POWER_QUERY.md) |
| **Transform** | `trf_*` | Business logic and enrichment | [POWER_QUERY.md](docs/etl/POWER_QUERY.md) |
| **Load** | `Ref_*`, `Fact_*` | Final tables in semantic model | [BUSINESS_RULES.md](docs/business-rules/BUSINESS_RULES.md) |

### Query Group Organization (in `model.tmdl`)

```
Parameters_sources/
├── functions/         # fx_* helper functions
├── parameters/        # p_*, Param_* configuration
└── sources/           # Dataflow connections

Staging/
├── Yardi files/       # stg_Comm*, stg_Common*, stg_Euro*
└── Other files/       # stg_countries_codes, stg_Valuators

Transform/
├── 0-Assets has area for lease
├── 1-Split properties into assets and legal entities
├── 3-Create lease table and its attributes
├── 4-Enhance charge schedule/
│   ├── 4-1-Transform fact tables
│   ├── 4-2-Split Charge Schedule between charges and other infos
│   ├── 4-3-Get data of Units
│   ├── 4-4-For multiple unit count, split amount per area
│   ├── 4-5-Calculate final Charges and add vacancy items
│   └── 4-6-Parkings
├── 05-Other queries
└── 06-Valuators

Load/
├── Dimension tables/  # Ref_* tables
├── Fact tables/       # Fact_* tables
└── Error checks/      # ETL_Quality_Checks

Diagnostics/           # Debug queries
```

### Semantic Model Tables

**Dimension Tables (Ref_*):**

| Table | Description | Key Columns |
|-------|-------------|-------------|
| `Ref_Assets` | Properties with legal entity, country, valuator | `Asset Code`, `Legal entity Code` |
| `Ref_Leases` | Lease details with computed columns | `ItemId`, `Prop_Lease_Seq_Code` |
| `Ref_Units` | Rental units linked to assets | `Prop_Unit_Code`, `Asset Code` |
| `Ref_Legal_Entities` | Legal entities and funds | `Legal entity Code`, `Fund` |
| `Ref_Valuators` | Asset valuators | `Valuator Code` |
| `Ref_Calculations` | Pivot table for dynamic measures | `Index`, `Category` |

**Fact Tables (Fact_*):**

| Table | Description | Key Columns |
|-------|-------------|-------------|
| `Fact_Lease_Schedule` | Rent charges with FX rate calculations | `ItemId`, `Annual_Amount_cur`, `FX_Rate` |
| `Fact_Unit_Areas` | Rentable areas per unit | `Prop_Unit_Code`, `Contracted Area` |
| `Fact_Unit_BuiltAreas` | Built areas per unit | `Prop_Unit_Code`, `Built Area` |
| `Fact_Lease_Options` | Break options and renewal dates | `Prop_Lease_Seq_Code`, `Option_Date` |
| `Fact_FX_rates` | Currency exchange rates | `From_Currency`, `FX_Date`, `FX_Rate` |
| `Fact_Security_Deposit` | Security deposits | `Prop_Lease_Seq_Code`, `Deposit_Amount` |
| `Fact_Deposit_Charges` | Deposit charge details | `Prop_Lease_Seq_Code` |
| `Fact_BankGuarantees` | Bank guarantees | `Prop_Lease_Seq_Code`, `Bank guarantee` |
| `Fact_Parking_rented` | Rented parking spaces | `Prop_Unit_Code`, `Nb_Parking` |
| `Fact_Free_Rents` | Free rent periods | `Prop_Lease_Seq_Code`, `Free_Rent_Amount` |
| `Fact_UnitsXrefLeases` | Unit-lease cross-references with dates | `ItemId`, `Unit_Start_Date`, `Unit_End_Date` |
| `Fact_Unit_Move_out` | Unit move-out events | `ItemId`, `Unit_Move_out_Date` |
| `Fact_Calendar` | Date dimension for time-based analysis | `Date` |

**Helper Tables (for DAX dispatcher patterns):**

| Table | Description |
|-------|-------------|
| `Fact_Free_Rents_Measures` | Pivot values for free rent dispatcher (`From1`-`From9`, `To1`-`To9`, `Amt1`-`Amt9`) |
| `Fact_Step_Rents_Measures` | Pivot values for step rent dispatcher |

### Key Relationships

```
Ref_Legal_Entities (1) ←─── (*) Ref_Assets (1) ←─── (*) Ref_Units
                                    ↑
                                    │ (1)
                                    ↓ (*)
                              Ref_Leases
                                    ↑
                                    │ (*)
                    ┌───────────────┼───────────────┐
                    ↓               ↓               ↓
           Fact_Lease_Schedule  Fact_Free_Rents  Fact_Lease_Options
                                    ↑
                                    │
                          Fact_UnitsXrefLeases (central junction table)
```

**Important**: `Fact_Calendar` has NO direct relationships - all date filtering uses virtual relationships via TREATAS or FILTER patterns in DAX.

---

## Key DAX Patterns

### Measure Architecture

The model uses a **dispatcher pattern** with `Ref_Calculations` table. The `_Schedule_measures` routes to specialized measures based on `Index`:

| Index | Category | Measure |
|-------|----------|---------|
| **Area & Parking** |||
| 2 | Area | `[Rentable area (sqm)]` |
| 3 | Parking | `[Nb Parking (u)]` |
| 53 | Area | `[Built Area (sqm)]` |
| **Rent & Charges - Monthly** |||
| 4-9 | Monthly | Rent, Service Charges, Rental Income (€/month, €/sqm/month) |
| **Rent & Charges - Annual** |||
| 10-15 | Annual | Annual Rent, Service Charges, Gross Rent (€/year, €/sqm/year) |
| **Indexation** |||
| 22-30, 47, 50 | Indexation | CPI Index, Last/Next Indexation, Index Method |
| **Lease Options** |||
| 31-38 | Options | Break Option Date, Remaining Duration, Option Type/Initiator |
| **WALT & WALB** |||
| 39 | WALB | `[Compound WALB]` |
| 40 | WALT | `[Compound WALT]` |
| **Securities** |||
| 41-44 | Securities | Deposit, Bank Guarantee, Expiration, Issuing Bank |
| **Other** |||
| 45 | Invoice | `[Invoice Frequency]` |
| 51-52 | Lease | Lease Start Date, Lease Term |

### Additional Dispatcher Measures

| Measure | Table | Purpose |
|---------|-------|---------|
| `_Free_Rent_measures` | Ref_Calculations | Dispatches free rent periods (From/To/Amt for ranks 1-9) |
| `_Step_Rent_measures` | Ref_Calculations | Dispatches step rent periods |

### Lease Selection Pattern

The `Is_Selected_lease_measure` is critical for determining which leases are active at a given date:

```dax
// Core logic: Filters Fact_UnitsXrefLeases to find active leases
VAR tbl_Rented_Units_Base =
    FILTER (
        ALL ( Fact_UnitsXrefLeases ),
        Fact_UnitsXrefLeases[Unit_Start_Date] <= _Date &&
        Fact_UnitsXrefLeases[Unit_End_Date] >= _Date &&
        NOT Fact_UnitsXrefLeases[ItemId] IN tbl_Fact_Unit_Move_Out &&
        NOT Fact_UnitsXrefLeases[ItemId] IN tbl_Fact_Lease_Move_Out
    )
// Then selects the latest amendment per lease-unit combination
```

### Context Helper Measures

| Measure | Purpose |
|---------|---------|
| `_ctx_Date` | Selected date or TODAY |
| `_ctx_ItemId` | Current ItemId from context |
| `_ctx_Prop_Lease_Seq` | Current Prop_Lease_Seq_Code |
| `_ctx_IsVacancy` | Vacancy flag |

### Calculated Columns

| Column | Table | Purpose |
|--------|-------|---------|
| `FX_Rate` | Fact_Lease_Schedule | Dynamic currency conversion |
| `Lease_Start_Date` | Ref_Leases | Original vs renewal start |
| `Lease Term` | Ref_Leases | Duration with tacit renewal handling |
| `Next Break Option Date` | Ref_Leases | Lookup from Fact_Lease_Options |

---

## File Formats

| Extension | Format | Purpose |
|-----------|--------|---------|
| `.tmdl` | Tabular Model Definition Language | Human-readable semantic model definitions |
| `.json` | JSON | Report visuals and page configurations |
| `.dax` | DAX | Query files for ad-hoc analysis and export |
| `.pbip` | Power BI Project | Project entry point |

---

## Export Tables (État Locatif)

### Architecture Decision: DAX Queries over Calculated Tables

**Decision**: Use DAX Query files (.dax) instead of calculated tables (.tmdl) for export functionality.

**Reason**: Calculated tables with complex measures cause memory exhaustion during model refresh due to:
1. `Is_Selected_lease_measure` evaluates 10+ virtual tables per row during FILTER
2. No relationship between `Fact_Calendar` and other tables causes cross-join behavior
3. TREATAS pattern creates virtual relationships on every iteration
4. 50+ CALCULATE calls per row in ADDCOLUMNS multiplies memory usage
5. Free/Step rent dispatchers add 18 heavy measure evaluations per row

**Export DAX Queries** (in `DAXQueries/`):

| File | Description | Columns |
|------|-------------|---------|
| `TS_Global_Format.dax` | Full tenancy schedule with all metrics | 71 |
| `TS_French_Rent_Charges.dax` | French market rent charges export | 32 |
| `TS_French_Free_Rent.dax` | French market free rent periods | 12 |
| `Data_Quality_Check.dax` | Data quality validation queries | - |
| `Regression_Test_Baseline.dax` | Baseline snapshot for regression testing | - |
| `Regression_Test_Compare.dax` | Compare against baseline after changes | - |

**Usage**: Execute via DAX Studio, Report Builder, or Power BI REST API for data export.

**Regression Testing Workflow**:
1. Before making model changes, run `Regression_Test_Baseline.dax` and export results
2. After changes, run `Regression_Test_Compare.dax`
3. Compare outputs to detect unintended calculation changes

**Important**: Do NOT convert these DAX queries to calculated tables - they will crash the model.

---

## Parameter Tables

All parameter tables are defined as named expressions in `expressions.tmdl` under `Parameters_sources\parameters` query group.

### Param_Property_Mappings

Maps old Yardi property codes to standardized codes.

| Column | Type | Description |
|--------|------|-------------|
| `New_Code` | text | Target standardized code |
| `Old_Code` | text | Source Yardi code to replace |

**Usage**: `Table.ToRows(Param_Property_Mappings)` in trf_CommProperties

### Param_Unit_Rental_Type_Mappings

Standardizes unit rental type names (e.g., "Retail c" → "Retail", "Office c" → "Office").

| Column | Type | Description |
|--------|------|-------------|
| `Old_Value` | text | Original value |
| `New_Value` | text | Standardized value |

### Param_Parking_Covered_Codes

French charge codes indicating covered/underground parking (overrides default "Parking Uncovered").

| Column | Type | Description |
|--------|------|-------------|
| `Charge_Code` | text | French charge code (e.g., "fr109", "fr128") |

---

## Quality Assurance

### ETL Quality Checks

The `ETL_Quality_Checks` Power Query expression (in `Load\Error checks` query group) performs 8 automated validations:

| # | Category | Check | Table | Threshold |
|---|----------|-------|-------|-----------|
| 1 | DUPLICATES | Duplicate ItemId | trf_Leases | = 0 |
| 2 | DATE CONSISTENCY | Lease Start > End Date | trf_Leases | = 0 |
| 3 | DATE CONSISTENCY | Charge Start > End Date | trf_ChargeSchedule_Final | = 0 |
| 4 | CURRENCY | Missing FX Rates | trf_FX_rates | = 0 |
| 5 | NULL VALUES | Null ItemId | trf_Leases | = 0 |
| 6 | NULL VALUES | Null Lease Code | trf_Leases | = 0 |
| 7 | ORPHAN RECORDS | Charges without Lease | trf_ChargeSchedule_Final | = 0 |
| 8 | ROW COUNTS | Leases Table Not Empty | trf_Leases | > 0 |

**Output columns**: `Category`, `Check_Name`, `Table_Name`, `Error_Count`, `Status`, `Threshold`

See [ERROR_MONITORING.md](docs/quality/ERROR_MONITORING.md) for details.

### DAX Data Quality Check

Execute `DAXQueries/Data_Quality_Check.dax` after each refresh to validate:
- Row counts
- Null values in primary keys
- Date consistency
- Duplicate detection
- Referential integrity
- Currency rate coverage

---

## Working with This Project

### MCP Server Integration

When Power BI Desktop is open with the model loaded, two MCP servers are available:

**powerbi-desktop** (quick operations):
```
manage_model_connection   # Connect/list models
list_objects              # List tables, measures, columns, relationships
run_dax                   # Execute DAX queries
analyze_table             # Describe, preview, or get column stats
search_model              # Search across model objects
get_vertipaq_stats        # Storage statistics
```

**powerbi-modeling-mcp** (CRUD operations):
```
measure_operations        # Create/Update/Delete/Get measures
table_operations          # Manage tables
column_operations         # Manage columns
relationship_operations   # Manage relationships
dax_query_operations      # Execute and validate DAX
```

**Workflow**: First connect via `manage_model_connection` (list → select), then use other tools.

**Quick Start Example** (run in sequence):
```
1. mcp__powerbi-desktop__manage_model_connection(operation: "list")
2. mcp__powerbi-desktop__manage_model_connection(operation: "select", model_id: "<id>")
3. mcp__powerbi-desktop__list_objects(type: "measures", table: "Ref_Leases")
4. mcp__powerbi-desktop__run_dax(query: "EVALUATE ROW(\"Test\", [MeasureName])")
```

### Opening the Project

1. Open `.pbip` file in Power BI Desktop (requires Fabric-enabled version)
2. TMDL files can be edited directly for model changes
3. The model uses `discourageImplicitMeasures` - prefer explicit DAX measures
4. Source culture is `fr-FR` with display culture `en-US`

### Key Files for Common Edits

| Task | File(s) to Edit |
|------|-----------------|
| Add/modify measures | `tables/*.tmdl` (find table containing measure) |
| Add/modify Power Query | `expressions.tmdl` |
| Change relationships | `relationships.tmdl` |
| Add calculated columns | `tables/<TableName>.tmdl` |
| Modify report visuals | `Report/definition/pages/*.json` |
| Update parameter mappings | `expressions.tmdl` (search for `Param_*`) |

### Test Mode

Enable test mode to limit data to a specific asset:

```m
// In expressions.tmdl
p_test_mode_asset_code = true
p_asset_code_for_test = "YOUR_ASSET_CODE"
```

There is also `p_lease_code_for_test` for lease-level testing.

### Validation Workflow

After editing TMDL or Power Query files:

1. **Open in Power BI Desktop** - TMDL syntax errors surface only when loading
2. **Refresh model** - Validates Power Query expressions and data types
3. **Run `Data_Quality_Check.dax`** in DAX Studio - Validates data integrity
4. **Run `Regression_Test_Baseline.dax`** - Compare metrics before/after changes

For measure changes specifically:
1. Test the measure in DAX Studio with `EVALUATE ROW("Result", [MeasureName])`
2. Verify results match expected business logic
3. Check dispatcher integration if measure is routed through `_Schedule_measures`

---

## Critical Warnings

> ⚠️ **READ THESE BEFORE MAKING ANY CHANGES**

1. **Do NOT convert DAX queries to calculated tables** - The export queries in `DAXQueries/` will crash the model if converted to calculated tables due to memory exhaustion from complex measure evaluations.

2. **Fact_Calendar has NO relationships** - All date filtering must use TREATAS or FILTER patterns. Adding direct relationships will break the model's date-based calculations.

3. **Amendment handling is complex** - The `Is_Selected_lease_measure` uses `MaxAmendSeq` logic to select the latest amendment. Any changes to lease selection must preserve this pattern.

4. **Test changes in Power BI Desktop** - TMDL syntax errors may not be apparent until the model is opened. Always validate after editing.

---

## Troubleshooting

### Common TMDL Errors

| Error | Cause | Fix |
|-------|-------|-----|
| "Property 'lineageTag' is required" | Missing GUID on new element | Generate UUID: `{xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx}` |
| "Invalid character" | Wrong indentation (spaces vs tabs) | TMDL requires tabs for indentation |
| "Column not found" | Calculated table column mismatch | Ensure column name matches DAX output exactly |
| Model won't load | Syntax error in .tmdl file | Check git diff, look for unclosed quotes or brackets |

### Power Query Errors

| Error | Cause | Fix |
|-------|-------|-----|
| "Expression.Error: circular reference" | Query depends on itself | Check named expression dependencies in `expressions.tmdl` |
| "DataSource.Error" | Dataflow connection issue | Verify workspace URL in `p_*` parameters |
| Table returns 0 rows | Test mode filtering | Check `p_test_mode_asset_code = false` |

### Model Refresh Failures

1. **Memory exhaustion** - Check for calculated tables using complex measures
2. **Timeout** - Reduce data scope with test mode parameters
3. **FX rate errors** - Ensure all currencies have rates in `stg_EuroFXRates`

---

## Development Rules

### Git Conventions

- **Branch naming**: `feature/<description>`, `fix/<description>`, `docs/<description>`
- **Commit messages**: Use conventional commits format
  - `feat(dax):` - New measure or calculation
  - `feat(etl):` - Power Query changes
  - `fix(model):` - Bug fixes in semantic model
  - `docs:` - Documentation updates
  - `refactor:` - Code restructuring without functional changes
- **PR descriptions**: Include what tables/measures were changed and validation steps taken
- **Before pushing**: Run `Data_Quality_Check.dax` to validate model integrity

### Consistency

- **Always verify consistency** across similar code patterns (measures, calculated tables, columns)
- When creating multiple similar elements, use the same approach everywhere
- Check that naming conventions are followed consistently (prefixes, casing, separators)

### Naming Conventions

| Element | Convention | Example |
|---------|------------|---------|
| Dimension tables | `Ref_*` | `Ref_Leases` |
| Fact tables | `Fact_*` | `Fact_Lease_Schedule` |
| Internal measures | `_*` | `_ctx_Date` |
| Reference measures | `M_*` | `M_Asset_Code` |
| Staging queries | `stg_*` | `stg_CommLeases` |
| Transform queries | `trf_*` | `trf_Leases` |
| Parameters | `p_*`, `Param_*` | `p_test_mode_asset_code` |
| Functions | `fx_*` | `fx_Extract_TypeErrors` |

### Documentation

- **Document each new addition** in the code with clear comments explaining:
  - Purpose of the measure/table/column
  - Dependencies on other elements
  - Any business logic or calculation rationale
- Update this CLAUDE.md file when adding significant new patterns or architectural changes
- **Always create documentation in both languages** (French and English):
  - French version: `docs/business-rules/REGLES_METIER.md`, `docs/quality/SURVEILLANCE_ERREURS.md`, `docs/etl/POWER_QUERY_FR.md`
  - English version: `docs/business-rules/BUSINESS_RULES.md`, `docs/quality/ERROR_MONITORING.md`, `docs/etl/POWER_QUERY.md`
  - Keep both versions synchronized when making updates

### Power Query Comments

Each Power Query expression should have a header comment:

```m
// ============================================================
// QueryName
// Purpose: What the query does
// Output: What it produces
// Dependencies: Required queries
// ============================================================
```

### TMDL Validation

- **Verify TMDL syntax** after each modification:
  - Check proper indentation (tabs for TMDL)
  - Verify all required properties are present (lineageTag, dataType, etc.)
  - Ensure column definitions match the calculated table output
- Test calculated tables in Power BI Desktop after changes to confirm they don't crash on refresh
- Validate relationships are correctly defined when adding new tables

---

## Documentation Index

See [docs/README.md](docs/README.md) for the complete documentation index.

| Category | Documents |
|----------|-----------|
| **Data Dictionary** | [EN](docs/data-dictionary/DATA_DICTIONARY.md) / [FR](docs/data-dictionary/DICTIONNAIRE_DONNEES.md) / [Excel](docs/data-dictionary/DATA_DICTIONARY.xlsx) |
| **DAX Reference** | [EN](docs/dax/DAX_REFERENCE.md) / [FR](docs/dax/DAX_REFERENCE_FR.md) |
| **ETL / Power Query** | [EN](docs/etl/POWER_QUERY.md) / [FR](docs/etl/POWER_QUERY_FR.md) |
| **Business Rules** | [EN](docs/business-rules/BUSINESS_RULES.md) / [FR](docs/business-rules/REGLES_METIER.md) |
| **Quality Monitoring** | [EN](docs/quality/ERROR_MONITORING.md) / [FR](docs/quality/SURVEILLANCE_ERREURS.md) |
| **Analysis** | [RAPPORT_ANALYSE_TENANCY_SCHEDULE.md](docs/analysis/RAPPORT_ANALYSE_TENANCY_SCHEDULE.md) |

---

## Resources

- **SQLBI**: DAX Patterns and best practices - https://www.sqlbi.com/
- **DAX Guide**: Complete function reference - https://dax.guide/
- **Power Query M Reference**: Microsoft documentation
- **DAX Studio**: Performance analysis tool - https://daxstudio.org/

