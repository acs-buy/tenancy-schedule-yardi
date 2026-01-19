# Report 2: Lease Expiry Profile & WALT Analysis - Enhanced Specification

> **Version 2.0 - Enhanced with Professional Visual Design & Data Storytelling**
>
> Based on market research from GoodData, Dealpath, JLL, and institutional real estate risk management practices.

---

## A. Market Benchmark Analysis

### Industry Best Practices (Sources: GoodData, Redirect Consulting, EPRA)

| Best Practice | Implementation |
|---------------|----------------|
| **WALT as Primary Metric** | Hero KPI with benchmark comparison |
| **WALB Distinction** | Separate break option analysis |
| **Waterfall Visualization** | Show rent erosion over time |
| **Heat Map Expiry View** | Asset × Year concentration matrix |
| **Risk Tiering** | Color-code by expiry urgency |
| **Tacit Renewal Handling** | Special treatment for French leases |
| **Action-Oriented Layout** | Sort by urgency, not alphabetically |

### WALT/WALB Benchmarks by Asset Class

| Asset Class | Market WALT | Target WALT | Risk Threshold |
|-------------|-------------|-------------|----------------|
| **Office (Prime)** | 4.5 years | 5.0+ years | < 3.0 years |
| **Office (Secondary)** | 3.5 years | 4.0+ years | < 2.5 years |
| **Retail (High Street)** | 5.0 years | 6.0+ years | < 3.5 years |
| **Retail (Shopping Center)** | 4.0 years | 5.0+ years | < 3.0 years |
| **Logistics/Warehouse** | 6.0 years | 7.0+ years | < 4.0 years |
| **Hotel** | 15.0 years | 15.0+ years | < 10.0 years |

### Competitive Analysis

| Feature | GoodData | Dealpath | **Our Implementation** |
|---------|----------|----------|------------------------|
| WALT waterfall | ✅ | ⚠️ | ✅ Planned |
| Break vs End distinction | ⚠️ | ✅ | ✅ Planned |
| Expiry heatmap | ✅ | ✅ | ✅ Planned |
| Tacit renewal tracking | ⚠️ | ⚠️ | ✅ (French focus) |
| Rolling 12M analysis | ✅ | ✅ | ✅ Planned |
| Tenant action flags | ⚠️ | ✅ | ✅ Planned |

---

## B. Enhanced Visual Design

### B.1 Page Layout Wireframe (16:9 - 1280×720px)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                              HEADER ZONE (64px)                                  │ │
│ │  Real Estate    LEASE EXPIRY PROFILE & WALT ANALYSIS      As of: [15/01/2026 ▼]  │ │
│ │                Portfolio Duration & Expiry Risk Assessment                       │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                             FILTER BAR (48px)                                    │ │
│ │  [Country ▼]  [Asset Class ▼]  [Expiry Type ▼]  [Horizon: 5Y ▼]  [Clear All]    │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                            KPI HERO ZONE (100px)                                 │ │
│ │ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐        │ │
│ │ │  4.2    │ │  2.8    │ │ €480K   │ │ €320K   │ │   18    │ │   3.2   │        │ │
│ │ │  WALT   │ │  WALB   │ │ Expiry  │ │ Break   │ │ Tacit   │ │ Avg Rem │        │ │
│ │ │ (years) │ │ (years) │ │  <12M   │ │  <12M   │ │Renewals │ │Duration │        │ │
│ │ │ 🟢>Avg  │ │ 🟡 Mon  │ │ 20%🔴   │ │ 13%🟡   │ │  7.0%   │ │ (years) │        │ │
│ │ └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘        │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌───────────────────────────────────────────────────────────────────────────────┐   │
│ │              PRIMARY VISUAL: LEASE EXPIRY WATERFALL (240px)                    │   │
│ │                                                                                │   │
│ │  €2.4M ─┬────────────────────────────────────────────────────────────────┐    │   │
│ │         │                                                                │    │   │
│ │         │  ┌──────┐                                                      │    │   │
│ │  €2.0M ─│  │-€200K│  ┌──────┐                                           │    │   │
│ │         │  │ 2025 │  │-€350K│  ┌──────┐                                 │    │   │
│ │  €1.5M ─│  └──────┘  │ 2026 │  │-€180K│  ┌──────┐                       │    │   │
│ │         │            └──────┘  │ 2027 │  │-€420K│  ┌──────┐ ┌──────┐    │    │   │
│ │  €1.0M ─│                      └──────┘  │ 2028 │  │-€280K│ │ €820K│    │    │   │
│ │         │                                └──────┘  │ 2029 │ │After │    │    │   │
│ │  €0.5M ─│                                          └──────┘ │ 2030 │    │    │   │
│ │         │                                                   └──────┘    │    │   │
│ │    €0 ──┴───────────────────────────────────────────────────────────────┘    │   │
│ │         Start  2025   2026   2027   2028   2029   After                      │   │
│ │                                                                                │   │
│ │  ■ Natural Expiry  ■ Break Option  ───── Cumulative Secured Rent             │   │
│ └───────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│ ┌───────────────────────────────────────┐ ┌───────────────────────────────────────┐ │
│ │      WALT BY ASSET (150px)            │ │    EXPIRY HEATMAP (150px)             │ │
│ │  ┌───────────────────────────────┐   │ │  ┌───────────────────────────────┐   │ │
│ │  │ Alpha    ████████████ 6.2 yrs│   │ │  │        │2025│2026│2027│2028│   │   │ │
│ │  │ Beta     ██████████   5.1 yrs│   │ │  │ Alpha  │ 50K│120K│  - │ 80K│   │   │ │
│ │  │ Gamma    ████████     4.0 yrs│   │ │  │ Beta   │  - │ 65K│ 90K│  - │   │   │ │
│ │  │ Delta    ██████ ┃    3.2 yrs│   │ │  │ Gamma  │ 85K│  - │ 45K│150K│   │   │ │
│ │  │ Epsilon  ████   ┃    2.1 yrs│   │ │  │ Delta  │120K│ 45K│  - │ 75K│   │   │ │
│ │  │          ┃ Portfolio Avg     │   │ │  └───────────────────────────────┘   │ │
│ │  └───────────────────────────────┘   │ │  Color: 🟢Low → 🟡Med → 🔴High       │ │
│ └───────────────────────────────────────┘ └───────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                    INSIGHT BANNER (40px) - Risk Alerts                           │ │
│ │  ⚠️ 3 leases (€125K) have breaks exercisable within 90 days                     │ │
│ │  📊 78% of rental income secured beyond 2027 (above 70% benchmark)              │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                      EXPIRING LEASES TABLE (140px)                               │ │
│ │  ┌──────┬─────────┬────────┬──────────┬──────────┬────────┬───────┬──────────┐ │ │
│ │  │ Type │  Date   │ Months │  Asset   │  Tenant  │  Rent  │   %   │  Action  │ │ │
│ │  ├──────┼─────────┼────────┼──────────┼──────────┼────────┼───────┼──────────┤ │ │
│ │  │🔴Brk │Mar 2025 │    3   │ Alpha    │ TenantA  │  €85K  │ 3.5%  │ URGENT   │ │ │
│ │  │🟡End │Jun 2025 │    6   │ Beta     │ TenantB  │ €120K  │ 5.0%  │ PLAN     │ │ │
│ │  │🟢Tac │   -     │   -    │ Gamma    │ TenantC  │  €45K  │ 1.9%  │ MONITOR  │ │ │
│ │  └──────┴─────────┴────────┴──────────┴──────────┴────────┴───────┴──────────┘ │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                              FOOTER (32px)                                       │ │
│ │  Last Refresh: 15/01/2026 08:30 | Source: Yardi | Page 2 of 5 | © Real Estate     │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### B.2 Break Option Focus View (Toggle)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                         BREAK OPTION ANALYSIS (Alternate View)                      │
├─────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                     │
│ ┌───────────────────────────────────────────────────────────────────────────────┐   │
│ │                    BREAK OPTIONS TIMELINE                                      │   │
│ │                                                                                │   │
│ │  Lease        │ Q1'25 │ Q2'25 │ Q3'25 │ Q4'25 │ Q1'26 │ Q2'26 │ Q3'26 │...   │   │
│ │  ─────────────┼───────┼───────┼───────┼───────┼───────┼───────┼───────┼─────  │   │
│ │  TenantA      │ 🔴●   │       │       │       │       │       │       │       │   │
│ │  TenantB      │       │ 🟡●   │       │       │       │       │       │       │   │
│ │  TenantC      │       │       │ 🟢●   │       │       │       │       │       │   │
│ │  TenantD      │       │       │       │       │ 🟢●   │       │       │       │   │
│ │  ─────────────┴───────┴───────┴───────┴───────┴───────┴───────┴───────┴─────  │   │
│ │                                                                                │   │
│ │  Legend: 🔴 <3 months (Urgent)  🟡 3-6 months (Soon)  🟢 6+ months (Normal)   │   │
│ └───────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│ ┌─────────────────────────────────────┐ ┌─────────────────────────────────────────┐ │
│ │  BREAK BY INITIATOR                 │ │  BREAK BY ASSET                         │ │
│ │  ┌───────────────────────────────┐  │ │  ┌───────────────────────────────────┐  │ │
│ │  │ Tenant     ████████████  65%  │  │ │  │ Alpha   ████████████  €320K      │  │ │
│ │  │ Landlord   ████            25% │  │ │  │ Beta    ████████      €180K      │  │ │
│ │  │ Mutual     ██              10% │  │ │  │ Gamma   ██████        €120K      │  │ │
│ │  └───────────────────────────────┘  │ │  │ Others  ████          €100K      │  │ │
│ │                                     │ │  └───────────────────────────────────┘  │ │
│ └─────────────────────────────────────┘ └─────────────────────────────────────────┘ │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

---

## C. KPI Card Design Specifications

### C.1 KPI Definitions

| # | KPI | Measure | Format | Threshold | Accent Color |
|---|-----|---------|--------|-----------|--------------|
| 1 | **WALT** | `[Compound WALT]` | 0.0 yrs | < 3 🔴, 3-5 🟡, > 5 🟢 | Dynamic |
| 2 | **WALB** | `[Compound WALB]` | 0.0 yrs | < 1 🔴, 1-2 🟡, > 2 🟢 | Dynamic |
| 3 | **Expiry <12M** | `[Rent Expiring 12M]` | €#,##0 | > 20% of total 🔴 | Dynamic |
| 4 | **Break <12M** | `[Break Exposure 12M]` | €#,##0 | > 15% of total 🔴 | Dynamic |
| 5 | **Tacit Renewals** | `[Count Tacit Renewals]` | #,##0 | Info only | `#2563EB` |
| 6 | **Avg Remaining** | `[Avg Remaining Duration]` | 0.0 yrs | < 2 🔴 | Dynamic |

### C.2 Enhanced KPI Card with Benchmark

```
┌───────────────────────────────────────────────────┐
│  ▲ +0.3 vs LY                             ⏱️      │  ← Trend + Icon
│                                                   │
│                 4.2                               │  ← Primary Value (32px)
│               years                               │  ← Unit (14px)
│                                                   │
│              WALT                                 │  ← Label (12px Gray)
│  ─────────────────────────────────────────────── │  ← Accent (Green = above benchmark)
│  Benchmark: 3.8 yrs | Status: ▲ Above            │  ← Comparison (10px)
└───────────────────────────────────────────────────┘

WALT Status Logic:
- WALT ≥ 5.0: "Strong" (Green)
- WALT ≥ 3.5: "Adequate" (Amber)
- WALT < 3.5: "At Risk" (Red)
```

### C.3 Percentage-Based KPIs

```
┌───────────────────────────────────────────────────┐
│  🔴 High Risk                             📋      │
│                                                   │
│               €480,000                            │
│                                                   │
│       Rent Expiring <12M                          │
│  ─────────────────────────────────────────────── │
│  20.0% of portfolio | 8 leases                   │
└───────────────────────────────────────────────────┘

Threshold Logic:
- > 20%: "High Risk" (Red)
- 10-20%: "Moderate" (Amber)
- < 10%: "Low" (Green)
```

---

## D. Chart Specifications

### D.1 Lease Expiry Waterfall (Primary Visual)

**Visual Type**: Waterfall Chart (or custom stacked column)

**Configuration**:
```yaml
Category: Expiry Year (2025, 2026, 2027, 2028, 2029, 2030+)
Values:
  - Start Value: [Annual Rent (€/year)] at report date
  - Decrements: [Rent Expiring by Year]
  - End Value: [Rent Secured Beyond Horizon]

Series (if stacked):
  - Natural Expiry: #5D6468
  - Break Option: #DC2626
  - Tacit (no expiry): #059669

Annotations:
  - Cumulative % remaining line overlay
  - "X% secured beyond 20XX" label

Styling:
  - Increase/Decrease colors match theme
  - Total bar in contrasting color
  - Data labels show absolute values
```

**DAX for Waterfall**:
```dax
// ============================================================
// Rent Expiring by Year
// Purpose: Calculate rent expiring in each future year
// ============================================================
Rent Expiring by Year =
VAR _Date = [_ctx_Date]
VAR _SelectedYear = SELECTEDVALUE('Expiry Years'[Year])
VAR _YearStart = DATE(_SelectedYear, 1, 1)
VAR _YearEnd = DATE(_SelectedYear, 12, 31)
RETURN
CALCULATE(
    [Annual Rent (€/year)],
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease_End_Date] >= _YearStart &&
        Ref_Leases[Lease_End_Date] <= _YearEnd
    )
)

// ============================================================
// Rent Secured Beyond Horizon
// Purpose: Rent from leases not expiring within analysis period
// ============================================================
Rent Secured Beyond Horizon =
VAR _Horizon = EDATE([_ctx_Date], 60)  // 5 years
RETURN
CALCULATE(
    [Annual Rent (€/year)],
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        (Ref_Leases[Lease_End_Date] > _Horizon || ISBLANK(Ref_Leases[Lease_End_Date]))
    )
)
```

### D.2 WALT by Asset (Bar Chart with Reference Line)

**Visual Type**: Clustered Bar Chart (Horizontal)

**Configuration**:
```yaml
Axis: Ref_Assets[Asset Name]
Values: [WALT by Asset] (calculated per asset)
Sort: Descending by WALT

Reference Line:
  Value: [Compound WALT] (portfolio average)
  Style: Dashed, 2px, #1A1A1A
  Label: "Portfolio Avg: X.X yrs"

Conditional Formatting:
  Above Reference: #059669
  Below Reference: #DC2626

Data Labels:
  Position: Outside end
  Format: "0.0 yrs"
  Font: 11px Segoe UI
```

**DAX for Asset-Level WALT**:
```dax
// ============================================================
// WALT by Asset
// Purpose: Calculate WALT for individual asset context
// ============================================================
WALT by Asset =
VAR _Date = [_ctx_Date]
VAR _TotalRent =
    CALCULATE(
        [Annual Rent (€/year)],
        ALLEXCEPT(Ref_Assets, Ref_Assets[Asset Name])
    )
VAR _WeightedDuration =
    SUMX(
        FILTER(
            Ref_Leases,
            [Is_Selected_lease_measure] = 1 &&
            Ref_Leases[Lease Name] <> "VACANCY"
        ),
        [Annual Rent (€/year)] * [Remaining Duration Until End]
    )
RETURN
DIVIDE(_WeightedDuration, _TotalRent, BLANK())
```

### D.3 Expiry Heatmap (Matrix with Conditional Formatting)

**Visual Type**: Matrix

**Configuration**:
```yaml
Rows: Ref_Assets[Asset Name]
Columns: 'Expiry Years'[Year] (2025, 2026, 2027, 2028, 2029)
Values: [Rent Expiring by Year]

Conditional Formatting:
  Background Color Scale:
    Min (€0): #FFFFFF (White)
    Mid: #FEF3C7 (Light Amber)
    Max: #FEE2E2 (Light Red)

  Rules:
    0 or Blank: No fill, show "-"
    > €100K: Bold font
    > €200K: Bold + Red background

Cell Format: €#,##0 (thousands: €#,##0K)
```

### D.4 Break Option Analysis Charts

**Donut: Break by Initiator**
```yaml
Values: [Break Option Rent]
Legend: Ref_Leases[Option Initiator]
  - Tenant: #DC2626 (Red - highest risk)
  - Landlord: #059669 (Green - controlled)
  - Mutual: #D97706 (Amber - negotiable)
```

**Bar: Break by Asset**
```yaml
Axis: Ref_Assets[Asset Name] (Top 5 by break exposure)
Values: [Break Exposure Amount]
Color: Single #DC2626
Data Labels: €#,##0
```

---

## E. Expiring Leases Table

### E.1 Matrix Configuration

**Columns**:

| # | Column | Measure/Field | Format | Width | Condition |
|---|--------|---------------|--------|-------|-----------|
| 1 | Type | `[Expiry Type Icon]` | Icon | 50px | 🔴/🟡/🟢 |
| 2 | Expiry Date | `[Next Expiry Date]` | DD/MM/YY | 80px | Urgency color |
| 3 | Months | `[Months Until Expiry]` | #,##0 | 60px | Urgency color |
| 4 | Asset | `Ref_Assets[Asset Name]` | Text | 120px | - |
| 5 | Tenant | `Ref_Leases[Lease Name]` | Text | 150px | - |
| 6 | Rent | `[Annual Rent (€/year)]` | €#,##0 | 90px | - |
| 7 | % Portfolio | `[Lease % of Portfolio]` | 0.0% | 70px | > 5% highlight |
| 8 | Area | `[Rentable area (sqm)]` | #,##0 | 70px | - |
| 9 | Action | `[Action Required]` | Badge | 80px | Dynamic |

### E.2 Expiry Type Icons

```dax
Expiry Type Icon =
SWITCH(
    [Expiry Type],
    "Break Option", "🔴",
    "Natural Expiry", "🟡",
    "Tacit Renewal", "🟢",
    "●"
)
```

### E.3 Action Required Logic

```dax
Action Required =
VAR _MonthsToExpiry = [Months Until Expiry]
VAR _ExpiryType = [Expiry Type]
RETURN
SWITCH(
    TRUE(),
    _ExpiryType = "Tacit Renewal", "MONITOR",
    _MonthsToExpiry <= 3, "URGENT",
    _MonthsToExpiry <= 6, "NEGOTIATE",
    _MonthsToExpiry <= 12, "PLAN",
    "MONITOR"
)

Action Required Color =
SWITCH(
    [Action Required],
    "URGENT", "#DC2626",
    "NEGOTIATE", "#D97706",
    "PLAN", "#2563EB",
    "MONITOR", "#9CA3AF",
    "#E5E7EB"
)
```

### E.4 Conditional Formatting

| Column | Condition | Format |
|--------|-----------|--------|
| **Months** | ≤ 3 | Background: `#FEE2E2`, Font: `#DC2626`, Bold |
| **Months** | 3-6 | Background: `#FEF3C7`, Font: `#D97706` |
| **Months** | 6-12 | Background: `#DBEAFE`, Font: `#2563EB` |
| **% Portfolio** | > 5% | Font: `#DC2626`, Bold |
| **Action** | URGENT | Badge: Red background, white text |
| **Action** | NEGOTIATE | Badge: Amber background, dark text |

---

## F. Data Storytelling Elements

### F.1 Narrative Framework

**Story Arc**: Duration Health → Risk Profile → Time-Critical Actions

1. **Duration Health** (WALT/WALB KPIs):
   - What is our weighted lease duration?
   - How does it compare to benchmarks?

2. **Risk Profile** (Waterfall + Heatmap):
   - When does rent come at risk?
   - Where is concentration highest?

3. **Time-Critical Actions** (Table + Insights):
   - Which leases need immediate attention?
   - What are the decision deadlines?

### F.2 Insight Generator Logic

```dax
// ============================================================
// Lease Expiry Insight
// Purpose: Generate actionable insight about expiry risk
// ============================================================
Lease Expiry Insight =
VAR _WALT = [Compound WALT]
VAR _Benchmark = 3.8
VAR _Expiry12M = [Rent Expiring 12M]
VAR _TotalRent = [Annual Rent (€/year)]
VAR _Expiry12M_Pct = DIVIDE(_Expiry12M, _TotalRent, 0)
VAR _Break90Days = [Break Leases 90 Days]
VAR _BreakRent90Days = [Break Rent 90 Days]

VAR _WALTInsight =
    IF(
        _WALT >= _Benchmark,
        "📊 Portfolio WALT of " & FORMAT(_WALT, "0.0") & " years is above market benchmark (" & FORMAT(_Benchmark, "0.0") & " yrs). ",
        "⚠️ Portfolio WALT of " & FORMAT(_WALT, "0.0") & " years is below market benchmark (" & FORMAT(_Benchmark, "0.0") & " yrs). "
    )

VAR _ExpiryInsight =
    IF(
        _Expiry12M_Pct > 0.20,
        "🔴 High expiry risk: " & FORMAT(_Expiry12M_Pct, "0.0%") & " of rent expires within 12 months. ",
        IF(
            _Expiry12M_Pct > 0.10,
            "🟡 Moderate expiry: " & FORMAT(_Expiry12M_Pct, "0.0%") & " expires in 12 months. ",
            "🟢 Low expiry risk: Only " & FORMAT(_Expiry12M_Pct, "0.0%") & " expires in 12 months. "
        )
    )

VAR _BreakInsight =
    IF(
        _Break90Days > 0,
        "⚠️ " & _Break90Days & " leases (€" & FORMAT(_BreakRent90Days/1000, "#,##0") & "K) have breaks exercisable within 90 days.",
        ""
    )

RETURN
_WALTInsight & _ExpiryInsight & _BreakInsight
```

### F.3 Risk Summary Card

```
┌─────────────────────────────────────────────────────────────┐
│ 📊 LEASE EXPIRY RISK SUMMARY                                │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  12-Month Outlook:                                          │
│  ────────────────────────────────────────────────────────  │
│  Total at Risk:       €480K (20.0% of portfolio)           │
│  Natural Expiry:      €320K (8 leases)                     │
│  Break Options:       €160K (5 leases)                     │
│                                                             │
│  Secured Rent:                                              │
│  ────────────────────────────────────────────────────────  │
│  Beyond 12 months:    €1.92M (80.0%)                       │
│  Beyond 24 months:    €1.45M (60.4%)                       │
│  Beyond 36 months:    €1.12M (46.7%)                       │
│                                                             │
│  💡 Recommendation: Focus on 3 break options in Q1         │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### F.4 Tacit Renewal Explainer

```
┌─────────────────────────────────────────────────────────────┐
│ ℹ️ TACIT RENEWALS (French Commercial Leases)                │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  18 leases (€680K annual rent) are in tacit renewal:       │
│                                                             │
│  • No fixed end date (lease continues until terminated)    │
│  • 6-month notice required for termination                 │
│  • Tenant has strong legal protection                      │
│  • Shown as "∞" in WALT calculations                       │
│                                                             │
│  ⚠️ These are excluded from expiry waterfall as they       │
│     have no contractual end date.                          │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## G. Enhanced DAX Measures

### G.1 Core Duration Measures

```dax
// ============================================================
// Months Until Expiry
// Purpose: Calculate months between today and lease end
// ============================================================
Months Until Expiry =
VAR _Date = [_ctx_Date]
VAR _EndDate = MAX(Ref_Leases[Lease_End_Date])
RETURN
IF(
    ISBLANK(_EndDate),
    BLANK(),  // Tacit renewal
    DATEDIFF(_Date, _EndDate, MONTH)
)

// ============================================================
// Remaining Duration Until End (Years)
// Purpose: Years remaining until lease end date
// ============================================================
Remaining Duration Until End =
VAR _Date = [_ctx_Date]
VAR _EndDate = MAX(Ref_Leases[Lease_End_Date])
RETURN
IF(
    ISBLANK(_EndDate),
    10,  // Tacit renewal: assume 10 years for WALT
    MAX(0, DATEDIFF(_Date, _EndDate, DAY) / 365.25)
)

// ============================================================
// Remaining Duration Until Break (Years)
// Purpose: Years remaining until next break option
// ============================================================
Remaining Duration Until Break =
VAR _Date = [_ctx_Date]
VAR _BreakDate = MAX(Ref_Leases[Next Break Option Date])
VAR _EndDate = MAX(Ref_Leases[Lease_End_Date])
VAR _EffectiveDate = MINX({_BreakDate, _EndDate}, [Value])
RETURN
IF(
    ISBLANK(_EffectiveDate),
    [Remaining Duration Until End],
    MAX(0, DATEDIFF(_Date, _EffectiveDate, DAY) / 365.25)
)
```

### G.2 Expiry Analysis Measures

```dax
// ============================================================
// Rent Expiring 12M
// Purpose: Total rent from leases expiring within 12 months
// ============================================================
Rent Expiring 12M =
VAR _Date = [_ctx_Date]
VAR _Horizon = EDATE(_Date, 12)
RETURN
CALCULATE(
    [Annual Rent (€/year)],
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] <> "VACANCY" &&
        NOT ISBLANK(Ref_Leases[Lease_End_Date]) &&
        Ref_Leases[Lease_End_Date] <= _Horizon &&
        Ref_Leases[Lease_End_Date] >= _Date
    )
)

// ============================================================
// Break Exposure 12M
// Purpose: Total rent from leases with break option in 12 months
// ============================================================
Break Exposure 12M =
VAR _Date = [_ctx_Date]
VAR _Horizon = EDATE(_Date, 12)
RETURN
CALCULATE(
    [Annual Rent (€/year)],
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] <> "VACANCY" &&
        NOT ISBLANK(Ref_Leases[Next Break Option Date]) &&
        Ref_Leases[Next Break Option Date] <= _Horizon &&
        Ref_Leases[Next Break Option Date] >= _Date
    )
)

// ============================================================
// Count Tacit Renewals
// Purpose: French leases in tacit renewal (no end date)
// ============================================================
Count Tacit Renewals =
CALCULATE(
    DISTINCTCOUNT(Ref_Leases[Lease Code]),
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        ISBLANK(Ref_Leases[Lease_End_Date]) &&
        Ref_Leases[Lease Name] <> "VACANCY"
    )
)

// ============================================================
// Average Remaining Duration
// Purpose: Simple average of remaining lease duration
// ============================================================
Avg Remaining Duration =
AVERAGEX(
    FILTER(
        Ref_Leases,
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] <> "VACANCY"
    ),
    [Remaining Duration Until End]
)
```

### G.3 Expiry Type Classification

```dax
// ============================================================
// Expiry Type (Calculated Column for Ref_Leases)
// Purpose: Categorize expiry as Break, End, or Tacit
// ============================================================
Expiry_Type =
VAR _NextBreak = Ref_Leases[Next Break Option Date]
VAR _EndDate = Ref_Leases[Lease_End_Date]
RETURN
SWITCH(
    TRUE(),
    ISBLANK(_EndDate), "Tacit Renewal",
    NOT ISBLANK(_NextBreak) && _NextBreak < _EndDate, "Break Option",
    "Natural Expiry"
)

// ============================================================
// Next Expiry Date
// Purpose: Earlier of break or end date
// ============================================================
Next Expiry Date =
VAR _NextBreak = MAX(Ref_Leases[Next Break Option Date])
VAR _EndDate = MAX(Ref_Leases[Lease_End_Date])
RETURN
SWITCH(
    TRUE(),
    ISBLANK(_EndDate), BLANK(),
    ISBLANK(_NextBreak), _EndDate,
    MIN(_NextBreak, _EndDate)
)
```

### G.4 Break-Specific Measures

```dax
// ============================================================
// Break Leases 90 Days
// Purpose: Count of leases with break exercisable in 90 days
// ============================================================
Break Leases 90 Days =
VAR _Date = [_ctx_Date]
VAR _Horizon = _Date + 90
RETURN
CALCULATE(
    DISTINCTCOUNT(Ref_Leases[Lease Code]),
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        NOT ISBLANK(Ref_Leases[Next Break Option Date]) &&
        Ref_Leases[Next Break Option Date] >= _Date &&
        Ref_Leases[Next Break Option Date] <= _Horizon
    )
)

// ============================================================
// Break Rent 90 Days
// Purpose: Rent at risk from 90-day break options
// ============================================================
Break Rent 90 Days =
VAR _Date = [_ctx_Date]
VAR _Horizon = _Date + 90
RETURN
CALCULATE(
    [Annual Rent (€/year)],
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        NOT ISBLANK(Ref_Leases[Next Break Option Date]) &&
        Ref_Leases[Next Break Option Date] >= _Date &&
        Ref_Leases[Next Break Option Date] <= _Horizon
    )
)
```

---

## H. Mobile Layout (Phone)

### H.1 Mobile Wireframe

```
┌─────────────────────────┐
│ Real Estate  [Date▼]      │  40px
├─────────────────────────┤
│ ┌─────────┐ ┌─────────┐ │
│ │  4.2    │ │  2.8    │ │  80px
│ │  WALT   │ │  WALB   │ │
│ │ 🟢>Avg  │ │ 🟡 Mon  │ │
│ └─────────┘ └─────────┘ │
│ ┌─────────┐ ┌─────────┐ │
│ │ €480K   │ │ €320K   │ │  80px
│ │Exp <12M │ │Brk <12M │ │
│ │  20%🔴  │ │  13%🟡  │ │
│ └─────────┘ └─────────┘ │
├─────────────────────────┤
│ 📊 Expiry Waterfall     │
│ ┌───────────────────┐   │  180px
│ │ [Simplified Bar]  │   │
│ │ 2025: -€200K     │   │
│ │ 2026: -€350K     │   │
│ │ [More...]        │   │
│ └───────────────────┘   │
├─────────────────────────┤
│ 📈 WALT by Asset        │
│ ┌───────────────────┐   │  120px
│ │ Alpha  ████ 6.2  │   │
│ │ Beta   ███  5.1  │   │
│ │ [More...]        │   │
│ └───────────────────┘   │
├─────────────────────────┤
│ ⚠️ 3 breaks in 90 days  │  40px
├─────────────────────────┤
│ 📋 Expiring Leases      │
│ ┌───────────────────┐   │
│ │🔴 TenantA | Mar25 │   │  Scroll
│ │ €85K | 3.5% | URG │   │
│ ├───────────────────┤   │
│ │🟡 TenantB | Jun25 │   │
│ │ €120K | 5.0% | PLN│   │
│ └───────────────────┘   │
├─────────────────────────┤
│ [🔍Filter] [📥Export]  │  48px
└─────────────────────────┘
```

---

## I. Export Configuration

### I.1 Excel Export Structure

**File Naming**: `Lease_Expiry_Profile_{Fund}_{YYYYMMDD}.xlsx`

**Sheet 1: Summary**
- KPI values (WALT, WALB, Expiry metrics)
- Filter context
- Report date

**Sheet 2: Expiry Timeline**
- Year-by-year expiry breakdown
- Cumulative secured rent

**Sheet 3: Expiring Leases**
- Full detail table with all columns
- Sorted by expiry date

**Sheet 4: WALT by Asset**
- Asset-level WALT/WALB values
- vs Portfolio average

**Sheet 5: Break Options**
- All leases with break options
- Notice dates and initiator

### I.2 PDF Export

**Page Layout**: A4 Landscape

**Page 1**: Executive Summary (KPIs + Waterfall)
**Page 2**: WALT by Asset + Expiry Heatmap
**Page 3**: Expiring Leases (top 20 by urgency)
**Page 4**: Break Options Detail
**Page 5**: Glossary and methodology

---

## J. Implementation Checklist

### Pre-Development
- [ ] Create Expiry Years parameter table (2025-2035)
- [ ] Verify break option data completeness
- [ ] Import theme JSON

### KPI Cards
- [ ] Create 6 hero KPI cards with thresholds
- [ ] Configure dynamic accent colors
- [ ] Add benchmark comparisons

### Primary Visuals
- [ ] Build Expiry Waterfall chart
- [ ] Create WALT by Asset bar chart with reference line
- [ ] Build Expiry Heatmap matrix
- [ ] Create Break Options analysis charts (toggle view)

### Table
- [ ] Configure Expiring Leases matrix
- [ ] Apply urgency conditional formatting
- [ ] Add Action Required column with badges
- [ ] Enable sorting by Months Until Expiry

### Insights
- [ ] Create DAX measures for smart narratives
- [ ] Build insight banner with conditional visibility
- [ ] Create Risk Summary card

### Interactivity
- [ ] Configure slicers (Country, Asset Class, Expiry Type, Horizon)
- [ ] Set up cross-filtering
- [ ] Create bookmarks (Standard View / Break Focus)

### Mobile
- [ ] Create phone layout
- [ ] Test simplified charts
- [ ] Verify touch interactions

### Export
- [ ] Configure Excel export
- [ ] Test PDF rendering
- [ ] Verify data accuracy

### Quality Assurance
- [ ] Validate WALT/WALB calculations
- [ ] Test expiry date logic
- [ ] Performance testing (< 3s load)
- [ ] Accessibility check

---

*Document Version: 2.0*
*Created: January 15, 2026*
*Author: Claude AI Assistant for ACS DataSolutions*
*Based on: Real Estate Brand Guidelines, GoodData/Dealpath Best Practices, EPRA Standards*
