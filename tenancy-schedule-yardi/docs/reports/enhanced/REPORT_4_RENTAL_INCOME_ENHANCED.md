# Report 4: Rental Income & Reversionary Potential - Enhanced Specification

> **Version 2.0 - Enhanced with Professional Visual Design & Data Storytelling**
>
> Based on market research from JLL Valuation Services, CBRE Research, RICS Red Book standards, and institutional real estate investment analysis best practices.

---

## A. Market Benchmark Analysis

### Industry Best Practices (Sources: JLL, CBRE, RICS, INREV)

| Best Practice | Implementation |
|---------------|----------------|
| **ERV Benchmarking** | Compare passing rent to Estimated Rental Value (ERV) |
| **Reversionary Gap Analysis** | Quantify under/over-rented positions |
| **Indexation Tracking** | Monitor CPI impact on rental income |
| **Rent Roll Waterfall** | Show rent changes over time |
| **PSM Analysis** | Compare rent per sqm across segments |
| **EPRA Earnings Focus** | Align with EPRA rental income metrics |
| **Currency Transparency** | Clear FX conversion display |

### Valuation Industry Standards

| Metric | Definition | Target/Benchmark |
|--------|------------|------------------|
| **Passing Rent** | Current contracted annual rent | Base metric |
| **ERV** | Market rent if re-let today | Valuer-provided |
| **Reversionary %** | (ERV - Passing) / Passing | ±10% = At Market |
| **Rent PSM** | Annual rent / Rentable area | Varies by asset class |
| **Indexation Uplift** | Annual CPI-linked increase | 2-3% typically |
| **Service Charge Ratio** | SC / Gross Rent | 15-25% typical |

### Competitive Analysis

| Feature | JLL Valuation | CBRE Analytics | **Our Implementation** |
|---------|---------------|----------------|------------------------|
| ERV comparison | ✅ | ✅ | ⚠️ Requires ERV input |
| Reversionary waterfall | ✅ | ⚠️ | ✅ Planned |
| Indexation calendar | ⚠️ | ✅ | ✅ Planned |
| Rent PSM heatmap | ✅ | ✅ | ✅ Planned |
| Currency conversion | ✅ | ✅ | ✅ Available |
| Trend analysis | ⚠️ | ✅ | ✅ Planned |

---

## B. Enhanced Visual Design

### B.1 Page Layout Wireframe (16:9 - 1280×720px)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                              HEADER ZONE (64px)                                  │ │
│ │  Real Estate    RENTAL INCOME & REVERSIONARY ANALYSIS     As of: [15/01/2026 ▼]  │ │
│ │                Portfolio Rental Performance Deep Dive                            │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                             FILTER BAR (48px)                                    │ │
│ │  [Asset ▼]  [Unit Type ▼]  [Index Method ▼]  [Reversionary ▼]  [Clear All]      │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                            KPI HERO ZONE (100px)                                 │ │
│ │ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐        │ │
│ │ │ €2.4M   │ │  €285   │ │ €380K   │ │ €2.78M  │ │ +€45K   │ │   42    │        │ │
│ │ │ Passing │ │  Avg    │ │ Service │ │  Gross  │ │  Last   │ │Upcoming │        │ │
│ │ │  Rent   │ │Rent PSM │ │ Charges │ │  Rent   │ │ Index.  │ │ Index.  │        │ │
│ │ │ +3.2%▲  │ │ +5.8%▲  │ │ ●stable │ │ +3.5%▲  │ │ +1.9%   │ │ 90 days │        │ │
│ │ └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘        │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌───────────────────────────────────────────────────────────────────────────────┐   │
│ │                     PRIMARY VISUAL: RENT TREEMAP (280px)                       │   │
│ │  ┌──────────────────────────────────┬─────────────────────┬─────────────────┐ │   │
│ │  │                                  │                     │                 │ │   │
│ │  │        ASSET ALPHA               │    ASSET BETA       │   ASSET GAMMA   │ │   │
│ │  │         €580,000                 │     €420,000        │    €350,000     │ │   │
│ │  │        €295/sqm ██               │    €310/sqm ███     │   €265/sqm █    │ │   │
│ │  │                                  │                     │                 │ │   │
│ │  ├──────────────────────────────────┼─────────────────────┼────────┬────────┤ │   │
│ │  │         ASSET DELTA              │   ASSET EPSILON     │  ZETA  │ Others │ │   │
│ │  │          €320,000                │     €280,000        │ €150K  │ €300K  │ │   │
│ │  └──────────────────────────────────┴─────────────────────┴────────┴────────┘ │   │
│ │  Color Scale: 🔵 Low PSM (€200) ───────────────────────── 🟠 High PSM (€350) │   │
│ └───────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│ ┌───────────────────────────────────────┐ ┌───────────────────────────────────────┐ │
│ │      RENT BY UNIT TYPE (150px)        │ │    RENT PSM BENCHMARK (150px)         │ │
│ │  ┌───────────────────────────────┐   │ │  ┌───────────────────────────────┐   │ │
│ │  │       ┌────┐                  │   │ │  │ Tenant A ████████░░ €280 (+5%)│   │ │
│ │  │ Office│////│ 55%  €1.32M      │   │ │  │ Tenant B ██████████ €310(+12%)│   │ │
│ │  │ Retail│    │ 25%  €600K       │   │ │  │ Tenant C ██████░░░░ €245 (-8%)│   │ │
│ │  │ Warehs│    │ 15%  €360K       │   │ │  │ Tenant D ████████░░ €275 (+3%)│   │ │
│ │  │ Other │    │  5%  €120K       │   │ │  │ Tenant E ████░░░░░░ €180(-15%)│   │ │
│ │  │       └────┘                  │   │ │  │          ■ Actual  ░ Target   │   │ │
│ │  └───────────────────────────────┘   │ │  └───────────────────────────────┘   │ │
│ └───────────────────────────────────────┘ └───────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                    INSIGHT BANNER (40px) - Indexation Focus                      │ │
│ │  📈 42 leases (€1.8M) scheduled for indexation in next 90 days                  │ │
│ │  💡 Average indexation uplift of +2.3% expected based on current CPI            │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                      RENT DETAIL MATRIX (160px min)                              │ │
│ │  ┌────────┬─────────┬───────┬───────┬───────┬───────┬───────┬───────┬────────┐ │ │
│ │  │ Asset  │ Tenant  │ Type  │  sqm  │ Rent  │  PSM  │Market │ Var%  │ Status │ │ │
│ │  ├────────┼─────────┼───────┼───────┼───────┼───────┼───────┼───────┼────────┤ │ │
│ │  │ Alpha  │TenantA  │Office │ 1,200 │€340K  │ €283  │ €300  │ -6%   │🟡Under │ │ │
│ │  │ Beta   │TenantB  │Retail │  850  │€280K  │ €329  │ €310  │ +6%   │🟢Over  │ │ │
│ │  │ Gamma  │TenantC  │Office │  500  │ €95K  │ €190  │ €280  │-32%   │🔴Under │ │ │
│ │  └────────┴─────────┴───────┴───────┴───────┴───────┴───────┴───────┴────────┘ │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                              FOOTER (32px)                                       │ │
│ │  Last Refresh: 15/01/2026 08:30 | Source: Yardi | Page 4 of 5 | © Real Estate     │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### B.2 Alternate Layout: Indexation Focus View

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                      INDEXATION CALENDAR VIEW (Toggle)                              │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│ ┌───────────────────────────────────────────────────────────────────────────────┐   │
│ │                    INDEXATION TIMELINE (Gantt-style)                           │   │
│ │                                                                                │   │
│ │  Lease        │ Jan │ Feb │ Mar │ Apr │ May │ Jun │ Jul │ Aug │ Sep │ Oct │   │   │
│ │  ─────────────┼─────┼─────┼─────┼─────┼─────┼─────┼─────┼─────┼─────┼─────┤   │   │
│ │  Tenant ABC   │  ●  │     │     │     │     │     │     │     │     │     │   │   │
│ │  Tenant XYZ   │     │  ●  │     │     │     │     │     │     │     │     │   │   │
│ │  Tenant DEF   │     │     │  ●  │     │     │     │     │     │     │     │   │   │
│ │  Tenant GHI   │     │     │     │  ●  │     │     │     │     │     │     │   │   │
│ │  ─────────────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┘   │   │
│ │                                                                                │   │
│ │  ● Indexation Date    ⬤ Indexed (Completed)                                  │   │
│ └───────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│ ┌───────────────────────────────────────┐ ┌───────────────────────────────────────┐ │
│ │      INDEXATION BY MONTH (Bar)        │ │    INDEX METHOD DISTRIBUTION          │ │
│ │  ┌───────────────────────────────┐   │ │  ┌───────────────────────────────┐   │ │
│ │  │      15                       │   │ │  │       ┌────┐                  │   │ │
│ │  │ ┌───┐     ┌───┐              │   │ │  │  ICC  │////│ 45%              │   │ │
│ │  │ │   │12   │   │ 8            │   │ │  │  ILC  │    │ 35%              │   │ │
│ │  │ │   │┌───┐│   │┌───┐  5      │   │ │  │  ILAT │    │ 12%              │   │ │
│ │  │ │   ││   ││   ││   │┌───┐  2 │   │ │  │ Other │    │  8%              │   │ │
│ │  │ └───┴┴───┴┴───┴┴───┴┴───┴────│   │ │  │       └────┘                  │   │ │
│ │  │ Jan  Feb  Mar  Apr  May  Jun │   │ │  └───────────────────────────────┘   │ │
│ │  └───────────────────────────────┘   │ │                                      │ │
│ └───────────────────────────────────────┘ └───────────────────────────────────────┘ │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

---

## C. KPI Card Design Specifications

### C.1 KPI Definitions

| # | KPI | Measure | Format | Trend Source | Accent Color |
|---|-----|---------|--------|--------------|--------------|
| 1 | **Passing Rent** | `[Annual Rent (€/year)]` | €#,##0 | YoY % | `#5D6468` |
| 2 | **Avg Rent PSM** | `[Annual Rent (€/sqm/year)]` | €#,##0.00 | YoY % | Dynamic |
| 3 | **Service Charges** | `[Annual Service Charges (€/year)]` | €#,##0 | YoY % | `#5D6468` |
| 4 | **Gross Rent** | `[Annual Gross Rent (€/year)]` | €#,##0 | YoY % | `#5D6468` |
| 5 | **Last Indexation** | `[Last rent increase (€/year)]` | €#,##0 | vs Prior | `#059669` |
| 6 | **Upcoming Indexations** | `[Count Upcoming Indexations]` | #,##0 | 90-day count | `#2563EB` |

### C.2 Enhanced KPI Card Layout

```
┌───────────────────────────────────────────────────┐
│  ▲ +3.2% YoY                              💶      │  ← Trend (12px) + Icon
│                                                   │
│              €2,400,000                           │  ← Primary Value (32px Bold)
│                                                   │
│          Passing Rent (EUR)                       │  ← Label (12px Gray)
│  ─────────────────────────────────────────────── │  ← Accent Line (3px)
│  Budget: €2.32M | Variance: +3.4%                │  ← Comparison (10px)
└───────────────────────────────────────────────────┘

Conditional Formatting for Rent PSM:
- Above asset class benchmark: Green (#059669)
- At benchmark (±5%): Gray (#5D6468)
- Below benchmark: Red (#DC2626)
```

### C.3 Secondary KPI Row (Optional - Advanced View)

```
┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐
│ €245.50 │ │ €310.00 │ │  18.5%  │ │ +€125K  │
│  Min    │ │   Max   │ │ SC as % │ │Reversion│
│Rent PSM │ │Rent PSM │ │ Gross   │ │Potential│
└─────────┘ └─────────┘ └─────────┘ └─────────┘
```

---

## D. Chart Specifications

### D.1 Rent Treemap (Primary Visual)

**Visual Type**: Treemap

**Configuration**:
```yaml
Group: Ref_Assets[Asset Name]
Size: [Annual Rent (€/year)]
Color: [Annual Rent (€/sqm/year)]

Color Scale:
  Min: €200/sqm → #DBEAFE (Light Blue)
  Mid: €275/sqm → #FBBF24 (Amber)
  Max: €350/sqm → #DC2626 (Orange-Red)

Data Labels:
  Line 1: Asset Name (Bold)
  Line 2: €{Rent} formatted
  Line 3: €{PSM}/sqm

Tooltip:
  - Asset Name
  - Annual Rent
  - Rent PSM
  - Rentable Area
  - Occupancy %
  - Top Tenant
```

**DAX for Treemap Color**:
```dax
Rent PSM Color =
VAR _PSM = [Annual Rent (€/sqm/year)]
RETURN
SWITCH(
    TRUE(),
    _PSM >= 320, "#DC2626",  // Premium
    _PSM >= 280, "#F59E0B",  // Above average
    _PSM >= 240, "#FBBF24",  // Average
    _PSM >= 200, "#A3E635",  // Below average
    "#DBEAFE"                 // Value
)
```

### D.2 Rent by Unit Type (Donut Chart)

**Visual Type**: Donut Chart

**Configuration**:
```yaml
Values: [Annual Rent (€/year)]
Legend: Ref_Leases[Unit Rental_Type]
Inner Radius: 60%

Colors:
  - Office: #5D6468
  - Retail: #1E3A5F
  - Warehouse: #059669
  - Hotel: #D97706
  - Parking: #9CA3AF
  - Other: #E5E7EB

Center Label:
  Value: Total Rent
  Format: €#,##0

Data Labels:
  Show: Percentage + Absolute Value
  Position: Outside
  Font: 11px Segoe UI
```

### D.3 Rent PSM Benchmark Chart (Bullet/Bar Comparison)

**Visual Type**: Clustered Bar Chart with Target Line

**Configuration**:
```yaml
Axis: Ref_Leases[Lease Name] (Top 10 by rent)
Values:
  - Actual: [Annual Rent (€/sqm/year)]
  - Target: [Market Rent PSM] (reference)

Styling:
  Actual Bar: Dynamic color based on variance
  Target Line: Dashed, #1A1A1A
  Variance Label: Show as % difference

Conditional Formatting:
  > Target: #059669 (Green)
  Within 5%: #5D6468 (Gray)
  < Target: #DC2626 (Red)
```

**DAX for PSM Variance**:
```dax
Rent PSM Variance % =
VAR _Actual = [Annual Rent (€/sqm/year)]
VAR _Market = [Market Rent PSM]
RETURN
DIVIDE(_Actual - _Market, _Market, BLANK())

Rent PSM Variance Status =
VAR _Variance = [Rent PSM Variance %]
RETURN
SWITCH(
    TRUE(),
    ISBLANK(_Variance), "No Benchmark",
    _Variance > 0.05, "Over-rented",
    _Variance < -0.05, "Under-rented",
    "At Market"
)
```

### D.4 Indexation Timeline (Gantt-Style)

**Visual Type**: Custom visual or Matrix with conditional formatting

**Configuration**:
```yaml
Rows: Ref_Leases[Lease Name]
Columns: Months (Jan-Dec)
Values: Indexation indicator (1 = scheduled, 0 = none)

Visual Encoding:
  - Circle (●): Upcoming indexation
  - Filled Circle (⬤): Completed indexation
  - Empty: No indexation scheduled

Colors:
  Upcoming (within 30 days): #DC2626 (urgent)
  Upcoming (31-90 days): #D97706 (soon)
  Upcoming (90+ days): #5D6468 (normal)
  Completed: #059669 (done)
```

---

## E. Rent Analysis Table

### E.1 Matrix Configuration

**Columns**:

| # | Column | Measure/Field | Format | Width |
|---|--------|---------------|--------|-------|
| 1 | Asset | `Ref_Assets[Asset Name]` | Text | 120px |
| 2 | Tenant | `Ref_Leases[Lease Name]` | Text | 150px |
| 3 | Unit Type | `Ref_Leases[Unit Rental_Type]` | Text | 80px |
| 4 | Area (sqm) | `[Rentable area (sqm)]` | #,##0 | 80px |
| 5 | Annual Rent | `[Annual Rent (€/year)]` | €#,##0 | 100px |
| 6 | Rent PSM | `[Annual Rent (€/sqm/year)]` | €#,##0.00 | 90px |
| 7 | Market PSM | `[Market Rent PSM]` | €#,##0.00 | 90px |
| 8 | Variance | `[Rent PSM Variance %]` | +0.0% | 70px |
| 9 | Status | `[Rent PSM Variance Status]` | Icon+Text | 80px |
| 10 | Index Method | `Index Method` | Text | 80px |
| 11 | Last Index | `Last Indexation date` | DD/MM/YY | 80px |
| 12 | Next Index | `Next Indexation date` | DD/MM/YY | 80px |
| 13 | Last Increase | `[Last rent increase (€/year)]` | €#,##0 | 90px |

### E.2 Conditional Formatting

| Column | Condition | Format |
|--------|-----------|--------|
| **Rent PSM** | > Asset avg +20% | Background: `#DCFCE7` |
| **Rent PSM** | < Asset avg -20% | Background: `#FEF3C7` |
| **Variance** | > +10% | Font: `#059669`, Bold |
| **Variance** | < -10% | Font: `#DC2626`, Bold |
| **Status** | "Over-rented" | Icon: 🟢 + Green text |
| **Status** | "At Market" | Icon: 🔵 + Gray text |
| **Status** | "Under-rented" | Icon: 🟡/🔴 + Orange/Red text |
| **Next Index** | < 30 days | Background: `#FEE2E2` |
| **Next Index** | 30-90 days | Background: `#FEF3C7` |

### E.3 Sorting Options

- Default: Annual Rent (Descending)
- Secondary: Rent PSM Variance % (for reversionary analysis)
- Tertiary: Next Indexation Date (for indexation planning)

---

## F. Data Storytelling Elements

### F.1 Narrative Framework

**Story Arc**: Current Income → Composition → Benchmarking → Future Outlook

1. **Current Income** (KPI Cards):
   - What is our total rental income?
   - What are we collecting in service charges?

2. **Composition** (Treemap + Donut):
   - Which assets drive the most income?
   - How is rent distributed by unit type?

3. **Benchmarking** (PSM Chart):
   - Are we collecting market rents?
   - Which leases are under/over-rented?

4. **Future Outlook** (Indexation):
   - What indexation income is coming?
   - Which leases need rent review?

### F.2 Insight Generator Logic

```dax
// ============================================================
// Rental Income Insight
// Purpose: Generate contextual insight about rental performance
// ============================================================
Rental Income Insight =
VAR _TotalRent = [Annual Rent (€/year)]
VAR _AvgPSM = [Annual Rent (€/sqm/year)]
VAR _UnderRentedCount =
    CALCULATE(
        DISTINCTCOUNT(Ref_Leases[Lease Code]),
        FILTER(ALL(Ref_Leases), [Rent PSM Variance %] < -0.10)
    )
VAR _UnderRentedValue =
    CALCULATE(
        [Annual Rent (€/year)],
        FILTER(ALL(Ref_Leases), [Rent PSM Variance %] < -0.10)
    )
VAR _UpcomingIndex = [Count Upcoming Indexations]
VAR _ExpectedUplift = [Expected Indexation Uplift €]

RETURN
IF(
    _UnderRentedCount > 0,
    "💡 " & _UnderRentedCount & " leases (€" & FORMAT(_UnderRentedValue/1000, "#,##0") & "K) are under-rented vs market. " &
    "Potential reversion of €" & FORMAT([Reversion Potential €]/1000, "#,##0") & "K at next renewal.",
    "✅ Portfolio rents are aligned with market benchmarks."
) &
IF(
    _UpcomingIndex > 0,
    " | 📈 " & _UpcomingIndex & " indexations in 90 days, expected uplift: €" & FORMAT(_ExpectedUplift/1000, "#,##0") & "K",
    ""
)
```

### F.3 Reversionary Potential Summary Card

```
┌─────────────────────────────────────────────────────────────┐
│ 📊 REVERSIONARY SUMMARY                                     │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Under-Rented Leases:     15 (€1.2M annual rent)           │
│  Average Under-Rent:      -12.5%                           │
│  Reversion Potential:     +€150K at market rent            │
│                                                             │
│  Over-Rented Leases:      8 (€620K annual rent)            │
│  Average Over-Rent:       +8.2%                            │
│  Risk at Renewal:         -€51K if reverts to market       │
│                                                             │
│  Net Reversionary:        +€99K (+4.1% of passing rent)    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### F.4 Indexation Calendar Summary

```
┌─────────────────────────────────────────────────────────────┐
│ 📅 INDEXATION OUTLOOK (Next 12 Months)                      │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Q1 2026:   18 leases  │  €780K base  │  Est. +€18K uplift │
│  Q2 2026:   24 leases  │  €950K base  │  Est. +€22K uplift │
│  Q3 2026:   15 leases  │  €620K base  │  Est. +€14K uplift │
│  Q4 2026:   22 leases  │  €840K base  │  Est. +€19K uplift │
│  ─────────────────────────────────────────────────────────  │
│  Total:     79 leases  │  €3.19M base │  Est. +€73K uplift │
│                                                             │
│  Assumptions: ICC +2.3%, ILC +2.1%, ILAT +2.5%             │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## G. Enhanced DAX Measures

### G.1 Core Rental Measures

```dax
// ============================================================
// Annual Service Charges (EUR)
// Purpose: Total service charges converted to EUR
// ============================================================
Annual Service Charges (€/year) =
CALCULATE(
    SUMX(
        FILTER(
            Fact_Lease_Schedule,
            Fact_Lease_Schedule[Charge Type] = "Service Charges"
        ),
        Fact_Lease_Schedule[Annual_Amount_cur] * Fact_Lease_Schedule[FX_Rate]
    )
)

// ============================================================
// Annual Gross Rent (EUR)
// Purpose: Total of rent + service charges
// ============================================================
Annual Gross Rent (€/year) =
[Annual Rent (€/year)] + [Annual Service Charges (€/year)]

// ============================================================
// Service Charge Ratio
// Purpose: SC as percentage of gross rent
// ============================================================
Service Charge Ratio % =
DIVIDE(
    [Annual Service Charges (€/year)],
    [Annual Gross Rent (€/year)],
    0
)
```

### G.2 Rent PSM Analysis

```dax
// ============================================================
// Min Rent PSM
// Purpose: Lowest rent per sqm in selection
// ============================================================
Min Rent PSM =
MINX(
    FILTER(
        Ref_Leases,
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] <> "VACANCY"
    ),
    DIVIDE(
        [Annual Rent (€/year)],
        [Rentable area (sqm)],
        BLANK()
    )
)

// ============================================================
// Max Rent PSM
// Purpose: Highest rent per sqm in selection
// ============================================================
Max Rent PSM =
MAXX(
    FILTER(
        Ref_Leases,
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] <> "VACANCY"
    ),
    DIVIDE(
        [Annual Rent (€/year)],
        [Rentable area (sqm)],
        BLANK()
    )
)

// ============================================================
// Rent PSM Variance Status
// Purpose: Categorize rent vs market benchmark
// ============================================================
Rent PSM Variance Status =
VAR _Variance = [Rent PSM Variance %]
RETURN
SWITCH(
    TRUE(),
    ISBLANK(_Variance), "No Benchmark",
    _Variance > 0.05, "Over-rented",
    _Variance >= -0.05, "At Market",
    _Variance >= -0.15, "Slightly Under",
    "Significantly Under"
)
```

### G.3 Reversionary Analysis

```dax
// ============================================================
// Reversion Potential (€)
// Purpose: Potential rent increase if all reverted to market
// ============================================================
Reversion Potential € =
SUMX(
    FILTER(
        Ref_Leases,
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] <> "VACANCY" &&
        [Rent PSM Variance %] < 0
    ),
    ([Market Rent PSM] - [Annual Rent (€/sqm/year)]) * [Rentable area (sqm)]
)

// ============================================================
// Under-Rented Lease Count
// Purpose: Count of leases below market rent
// ============================================================
Under-Rented Lease Count =
CALCULATE(
    DISTINCTCOUNT(Ref_Leases[Lease Code]),
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        [Rent PSM Variance %] < -0.05
    )
)

// ============================================================
// Over-Rented Lease Count
// Purpose: Count of leases above market rent
// ============================================================
Over-Rented Lease Count =
CALCULATE(
    DISTINCTCOUNT(Ref_Leases[Lease Code]),
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        [Rent PSM Variance %] > 0.05
    )
)
```

### G.4 Indexation Measures

```dax
// ============================================================
// Count Upcoming Indexations
// Purpose: Leases with indexation in next 90 days
// ============================================================
Count Upcoming Indexations =
VAR _Date = [_ctx_Date]
VAR _Horizon = _Date + 90
RETURN
CALCULATE(
    DISTINCTCOUNT(Ref_Leases[Lease Code]),
    FILTER(
        ALL(Fact_Lease_Schedule),
        Fact_Lease_Schedule[Next Indexation date] >= _Date &&
        Fact_Lease_Schedule[Next Indexation date] <= _Horizon
    )
)

// ============================================================
// Rent Subject to Indexation (90 days)
// Purpose: Total rent of leases with upcoming indexation
// ============================================================
Rent Subject to Indexation =
VAR _Date = [_ctx_Date]
VAR _Horizon = _Date + 90
RETURN
CALCULATE(
    [Annual Rent (€/year)],
    FILTER(
        ALL(Fact_Lease_Schedule),
        Fact_Lease_Schedule[Next Indexation date] >= _Date &&
        Fact_Lease_Schedule[Next Indexation date] <= _Horizon
    )
)

// ============================================================
// Expected Indexation Uplift (Estimated)
// Purpose: Estimate index increase based on current CPI
// Assumption: 2.3% average indexation rate
// ============================================================
Expected Indexation Uplift € =
VAR _RentSubject = [Rent Subject to Indexation]
VAR _IndexRate = 0.023  // Should be parameterized or from CPI table
RETURN
_RentSubject * _IndexRate

// ============================================================
// Indexation by Quarter (for timeline chart)
// Purpose: Count indexations grouped by quarter
// ============================================================
Indexation by Quarter =
VAR _CurrentQuarter = SELECTEDVALUE('Date'[Quarter])
RETURN
CALCULATE(
    DISTINCTCOUNT(Ref_Leases[Lease Code]),
    FILTER(
        Fact_Lease_Schedule,
        QUARTER(Fact_Lease_Schedule[Next Indexation date]) = _CurrentQuarter
    )
)
```

### G.5 Trend Measures

```dax
// ============================================================
// Rent YoY Change %
// Purpose: Year-over-year change in annual rent
// ============================================================
Rent YoY Change % =
VAR _CurrentRent = [Annual Rent (€/year)]
VAR _PriorRent =
    CALCULATE(
        [Annual Rent (€/year)],
        DATEADD(Fact_Calendar[Date], -1, YEAR)
    )
RETURN
DIVIDE(_CurrentRent - _PriorRent, _PriorRent, BLANK())

// ============================================================
// Rent PSM YoY Change %
// Purpose: Year-over-year change in rent per sqm
// ============================================================
Rent PSM YoY Change % =
VAR _CurrentPSM = [Annual Rent (€/sqm/year)]
VAR _PriorPSM =
    CALCULATE(
        [Annual Rent (€/sqm/year)],
        DATEADD(Fact_Calendar[Date], -1, YEAR)
    )
RETURN
DIVIDE(_CurrentPSM - _PriorPSM, _PriorPSM, BLANK())
```

---

## H. Mobile Layout (Phone)

### H.1 Mobile Wireframe

```
┌─────────────────────────┐
│ Real Estate  [Date▼]      │  40px
├─────────────────────────┤
│ ┌─────────┐ ┌─────────┐ │
│ │ €2.4M   │ │  €285   │ │  80px
│ │Passing  │ │Rent PSM │ │
│ └─────────┘ └─────────┘ │
│ ┌─────────┐ ┌─────────┐ │
│ │ €2.78M  │ │  +€45K  │ │  80px
│ │ Gross   │ │ Index.  │ │
│ └─────────┘ └─────────┘ │
├─────────────────────────┤
│ 📊 Rent by Asset        │
│ ┌───────────────────┐   │  200px
│ │  [TREEMAP]        │   │
│ │  Alpha   Beta     │   │
│ │  Gamma   Delta    │   │
│ └───────────────────┘   │
├─────────────────────────┤
│ 🏢 By Unit Type         │
│ ┌───────────────────┐   │  120px
│ │    [DONUT]        │   │
│ │ Office 55% | ...  │   │
│ └───────────────────┘   │
├─────────────────────────┤
│ 📈 42 indexations in    │  40px
│ next 90 days            │
├─────────────────────────┤
│ 📋 Rent Detail          │
│ ┌───────────────────┐   │
│ │ Alpha > TenantA   │   │  Scroll
│ │ €340K | €283 PSM  │   │
│ │ Status: 🟡 Under  │   │
│ ├───────────────────┤   │
│ │ Beta > TenantB    │   │
│ │ €280K | €329 PSM  │   │
│ │ Status: 🟢 Over   │   │
│ └───────────────────┘   │
├─────────────────────────┤
│ [🔍Filter] [📥Export]  │  48px
└─────────────────────────┘
```

---

## I. Export Configuration

### I.1 Excel Export Structure

**File Naming**: `Rental_Income_Analysis_{Fund}_{YYYYMMDD}.xlsx`

**Sheet 1: Summary**
- KPI values
- Filter context
- Report date

**Sheet 2: Rent by Asset**
- Asset Name, Annual Rent, Rent PSM, % of Total
- Subtotals by Fund/Country

**Sheet 3: Rent Detail**
- Full matrix with all 13 columns
- Conditional formatting preserved

**Sheet 4: Indexation Calendar**
- Lease, Index Method, Last/Next Date, Estimated Uplift

**Sheet 5: Reversionary Analysis**
- Under/Over-rented summary
- Potential values

### I.2 PDF Export

**Page Layout**: A4 Landscape

**Page 1**: Executive Summary (KPIs + Key Insights)
**Page 2**: Treemap + Charts
**Page 3**: Rent Detail Table (top 20 by rent)
**Page 4**: Indexation Calendar
**Page 5**: Appendix with methodology notes

---

## J. Implementation Checklist

### Pre-Development
- [ ] Verify ERV/Market Rent reference data available
- [ ] Create parameter table for indexation rate assumptions
- [ ] Import theme JSON

### KPI Cards
- [ ] Create 6 hero KPI cards
- [ ] Configure trend indicators
- [ ] Add tooltips with variance details

### Primary Visuals
- [ ] Build Rent Treemap with PSM coloring
- [ ] Configure Rent by Unit Type donut
- [ ] Create PSM Benchmark comparison chart
- [ ] Build Indexation Timeline (if using custom visual)

### Matrix
- [ ] Configure 13-column rent detail matrix
- [ ] Apply conditional formatting rules
- [ ] Enable sorting options
- [ ] Add drill-through to lease detail

### Insights
- [ ] Create DAX measures for smart narratives
- [ ] Build insight banner with conditional visibility
- [ ] Create reversionary summary card

### Interactivity
- [ ] Configure slicers (Asset, Unit Type, Index Method, Status)
- [ ] Set up cross-filtering
- [ ] Create bookmarks (Standard/Indexation Focus)

### Mobile
- [ ] Create phone layout
- [ ] Test on devices
- [ ] Verify chart readability

### Export
- [ ] Configure Excel export with formatting
- [ ] Test PDF rendering
- [ ] Verify PowerPoint export

### Quality Assurance
- [ ] Validate rent calculations match source
- [ ] Test indexation logic
- [ ] Performance testing (< 3s load)
- [ ] Accessibility check

--

*Document Version: 2.0*
*Created: January 15, 2026*
*Author: Claude AI Assistant for ACS DataSolutions*
*Based on: Real Estate Brand Guidelines, JLL/CBRE Valuation Standards, RICS Red Book*
