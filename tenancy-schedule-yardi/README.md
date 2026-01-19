# Tenancy Schedule (État Locatif) - Power BI Report

> **Transform commercial lease data into actionable insights**

Power BI report for managing and analyzing commercial real estate leases (état locatif) across a multi-country, multi-currency portfolio.

---

## The Challenge

Managing commercial real estate leases across multiple countries means dealing with:
- **4 different currencies** requiring real-time conversion to EUR
- **Multiple indexation systems** (ILC, ILAT, ICC, IPC) per country
- **Complex lease structures** with amendments, options, and tacit renewals
- **Vacancy tracking** across hundreds of rental units

## The Solution

This État Locatif (Tenancy Schedule) dashboard consolidates data from **Yardi** into a single source of truth, providing:

| Capability | Business Value |
|------------|----------------|
| **Multi-currency support** | All amounts converted to EUR for portfolio-level analysis |
| **Automated indexation tracking** | Never miss a rent review date |
| **WALT/WALB calculations** | Instant weighted average lease metrics |
| **Vacancy monitoring** | Track occupancy rates by asset |
| **Free rent & step rent visibility** | See future income changes |

---

## Key Metrics at a Glance

```
┌────────────────┬────────────────┬────────────────┬────────────────┐
│  ANNUAL RENT   │  SERVICE CHG   │     WALT       │     WALB       │
│   €/year       │    €/year      │    years       │    years       │
│  Per asset     │   Per asset    │  Weighted avg  │  To break opt  │
└────────────────┴────────────────┴────────────────┴────────────────┘
        │                │                │                │
        ▼                ▼                ▼                ▼
   Portfolio         Operating        Lease            Risk
   Revenue           Costs           Duration        Assessment
```

---

## Features

### Rent & Charges Management
- Annual and monthly rent calculations (€)
- Service charges tracking (€)
- Gross rent analysis (€/year, €/sqm/year)
- Invoice frequency monitoring

### Lease Analytics
- Active lease selection with amendment handling
- Vacancy management and tracking
- Tacit renewal detection (France-specific)
- Break option date tracking

### Indexation Tracking
- **ILC** - Indice des Loyers Commerciaux
- **ILAT** - Indice des Loyers des Activités Tertiaires
- **ICC** - Indice du Coût de la Construction
- **IPC/CPI** - Consumer Price Index

### Financial Guarantees
- Security deposit tracking (€)
- Bank guarantee monitoring with expiration dates
- Issuing bank information

### Portfolio Metrics
- **WALT** - Weighted Average Lease Term
- **WALB** - Weighted Average Lease to Break
- Occupancy and vacancy rates

---

## Countries Supported

| Country | Currency | Indexation | Features |
|---------|----------|------------|----------|
| France | EUR | ILC, ILAT, ICC | Tacit renewal, 3-6-9 leases |
| Germany | EUR | CPI | Standard commercial leases |
| Luxembourg | EUR | CPI | Standard commercial leases |
| Spain | EUR | IPC | Standard commercial leases |

---

## Prerequisites

- **Power BI Desktop** (Fabric/PBIP enabled version)
- Access to **Microsoft Fabric Dataflow** with Yardi data
- [DAX Studio](https://daxstudio.org/) (optional, for data exports)

## Quick Start for AI Assistants

When Power BI Desktop is open with the model loaded, use MCP servers:

```bash
# 1. List available models
mcp__powerbi-desktop__manage_model_connection(operation: "list")

# 2. Select a model
mcp__powerbi-desktop__manage_model_connection(operation: "select", model_id: "<id>")

# 3. Explore the model
mcp__powerbi-desktop__list_objects(type: "tables")
mcp__powerbi-desktop__list_objects(type: "measures", table: "Ref_Leases")

# 4. Test a measure
mcp__powerbi-desktop__run_dax(query: "EVALUATE ROW(\"Test\", [Annual Rent (EUR/year)])")
```

See [CLAUDE.md](CLAUDE.md) for full developer guide.

---

## Installation

```bash
# 1. Clone the repository
git clone <repository-url>

# 2. Open in Power BI Desktop
# Open "Tenancy Schedule.pbip"

# 3. Configure Dataflow connection
# Edit parameters in Power Query

# 4. Refresh the model
```

---

## Project Structure

```
Tenancy-Schedule/
├── Tenancy Schedule.pbip                    # Project entry point
├── Tenancy Schedule.Report/                 # Report definition
│   └── definition/
│       ├── pages/                           # Report pages (JSON)
│       └── report.json                      # Report settings
├── Tenancy Schedule.SemanticModel/          # Semantic model
│   ├── definition/
│   │   ├── model.tmdl                       # Model configuration
│   │   ├── relationships.tmdl               # Table relationships
│   │   ├── expressions.tmdl                 # Power Query M
│   │   └── tables/                          # Tables & DAX measures
│   └── DAXQueries/                          # Export queries
├── docs/                                    # Documentation
│   ├── analysis/                            # Analysis reports
│   ├── business-rules/                      # Business rules (EN/FR)
│   ├── data-dictionary/                     # Data dictionary (EN/FR/Excel/YAML)
│   ├── dax/                                 # DAX reference (EN/FR)
│   ├── etl/                                 # Power Query documentation (EN/FR)
│   └── quality/                             # Error monitoring (EN/FR)
├── README.md                                # This file
└── CLAUDE.md                                # Developer guide
```

---

## Data Model

### Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Yardi         │     │   Fabric        │     │   Power BI      │
│   (Source)      │ ──► │   Dataflow      │ ──► │   Semantic      │
│                 │     │   (stg_*)       │     │   Model         │
└─────────────────┘     └─────────────────┘     └─────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │   Power Query   │
                    │   Transform     │
                    │   (trf_*)       │
                    └─────────────────┘
```

### Dimension Tables (Ref_*)

| Table | Description |
|-------|-------------|
| `Ref_Assets` | Properties with legal entity and country |
| `Ref_Leases` | Lease details (tenant, duration, options) |
| `Ref_Units` | Rental units linked to assets |
| `Ref_Legal_Entities` | Legal entities and funds |
| `Ref_Valuators` | Asset valuators |
| `Ref_Calculations` | Pivot table for dynamic measure dispatching |

### Fact Tables (Fact_*)

| Table | Description |
|-------|-------------|
| `Fact_Lease_Schedule` | Rent schedule with FX rates |
| `Fact_Unit_Areas` | Rental areas per unit |
| `Fact_Unit_BuiltAreas` | Built areas per unit |
| `Fact_Lease_Options` | Break and renewal options |
| `Fact_Free_Rents` | Free rent periods |
| `Fact_Security_Deposit` | Security deposits |
| `Fact_Deposit_Charges` | Deposit charge details |
| `Fact_BankGuarantees` | Bank guarantees |
| `Fact_Parking_rented` | Rented parking spaces |
| `Fact_UnitsXrefLeases` | Unit-lease cross-references with dates |
| `Fact_Unit_Move_out` | Unit move-out events |
| `Fact_Calendar` | Date dimension (no direct relationships) |
| `Fact_FX_rates` | Currency exchange rates |

---

## Data Exports

DAX queries are available for exporting État Locatif data:

| File | Description | Columns |
|------|-------------|---------|
| `TS_Global_Format.dax` | Full export with all metrics | 71 |
| `TS_French_Rent_Charges.dax` | French market rent/charges | 32 |
| `TS_French_Free_Rent.dax` | French market free rent | 12 |
| `Data_Quality_Check.dax` | Data quality validation queries | - |

> **Warning**: Do NOT convert these DAX queries to calculated tables - they will cause memory exhaustion during model refresh.

### Using DAX Studio

1. Connect DAX Studio to the Power BI model
2. Open the desired `.dax` file
3. Execute the query (F5)
4. Export results (CSV, Excel, etc.)

---

## Quality Monitoring

### ETL Quality Checks (Power Query)

The `ETL_Quality_Checks` expression runs during model refresh and validates:
- Duplicate detection (ItemId)
- Date consistency (Start ≤ End)
- Missing FX rates for non-EUR currencies
- Null primary keys
- Orphan records (charges without leases)
- Non-empty tables

### DAX Quality Checks

Execute `Data_Quality_Check.dax` in DAX Studio for additional post-refresh validation.

---

## Configuration

### Test Mode

Limit data to a specific asset or lease for development:

```m
// Asset-level filtering
p_test_mode_asset_code = true
p_asset_code_for_test = "ASSET_CODE"

// Lease-level filtering
p_lease_code_for_test = "LEASE_CODE"
```

### Culture Settings

- Source culture: `fr-FR`
- Display culture: `en-US`
- Base currency: EUR

---

## Naming Conventions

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

---

## Documentation

| Category | EN | FR |
|----------|----|----|
| **Data Dictionary** | [DATA_DICTIONARY.md](docs/data-dictionary/DATA_DICTIONARY.md) | [DICTIONNAIRE_DONNEES.md](docs/data-dictionary/DICTIONNAIRE_DONNEES.md) |
| **DAX Reference** | [DAX_REFERENCE.md](docs/dax/DAX_REFERENCE.md) | [DAX_REFERENCE_FR.md](docs/dax/DAX_REFERENCE_FR.md) |
| **ETL / Power Query** | [POWER_QUERY.md](docs/etl/POWER_QUERY.md) | [POWER_QUERY_FR.md](docs/etl/POWER_QUERY_FR.md) |
| **Business Rules** | [BUSINESS_RULES.md](docs/business-rules/BUSINESS_RULES.md) | [REGLES_METIER.md](docs/business-rules/REGLES_METIER.md) |
| **Quality Monitoring** | [ERROR_MONITORING.md](docs/quality/ERROR_MONITORING.md) | [SURVEILLANCE_ERREURS.md](docs/quality/SURVEILLANCE_ERREURS.md) |

See also: [CLAUDE.md](CLAUDE.md) for developer guide and [docs/README.md](docs/README.md) for full documentation index.

---

## Contributing

See [CLAUDE.md](./CLAUDE.md) for development rules and code conventions.

### Key Principles

1. **Consistency** - Follow naming conventions strictly
2. **Documentation** - Document in both French and English
3. **Quality** - Run quality checks after changes
4. **Testing** - Test in Power BI Desktop before committing

---

## License

Internal project - ACS DataSolutions - All rights reserved.

---

## Contact

**ACS DataSolutions**

---

*Last updated: January 15, 2026*
