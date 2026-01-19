# Report 3: Vacancy & Occupancy Analysis - Enhanced Specification

> **Version**: 2.0 Enhanced
> **Last Updated**: January 15, 2026
> **Brand Alignment**: Real Estate Corporate Identity
> **Theme Reference**: `TENANCY_SCHEDULE_THEME.json`

---

## Executive Summary

This report provides comprehensive vacancy and occupancy analytics for portfolio managers, leasing teams, and property managers. It transforms raw vacancy data into actionable insights for optimizing asset utilization, accelerating leasing efforts, and maximizing rental income capture.

**Benchmark Standard**: Aligned with EPRA Best Practice Recommendations for Occupancy Rate disclosure and INREV Guidelines for fund vacancy reporting.

---

## 1. Business Objective

### 1.1 Purpose Statement

Monitor portfolio occupancy health at multiple levels (portfolio, asset, unit), identify vacant spaces requiring leasing action, track vacancy duration and potential income loss, and provide early warning signals for occupancy deterioration.

### 1.2 Target Users & Use Cases

| User Role | Primary Use Case | Review Frequency | Key Actions |
|-----------|------------------|------------------|-------------|
| **Asset Manager** | Portfolio health monitoring | Weekly | Identify underperforming assets |
| **Leasing Team** | Vacant unit tracking | Daily | Prioritize leasing efforts |
| **Property Manager** | Operational planning | Daily | Coordinate viewings & fit-outs |
| **Fund Manager** | Performance oversight | Monthly | Track vs. target occupancy |
| **Investor Relations** | Reporting preparation | Quarterly | EPRA vacancy rate disclosure |

### 1.3 Key Business Questions Answered

1. What is my current portfolio-wide occupancy rate vs. target?
2. Which assets have critically low occupancy requiring intervention?
3. How long have units been vacant and what's the income leakage?
4. What is the potential annual rent from filling vacant spaces?
5. Is occupancy trending upward or downward?
6. Which unit types have the highest vacancy concentration?
7. Are there seasonal patterns in vacancy?

---

## 2. Market Benchmark Analysis

### 2.1 Industry Standards Reference

| Metric | EPRA Standard | INREV Definition | Market Practice |
|--------|---------------|------------------|-----------------|
| **Occupancy Rate** | Physical % (sqm basis) | Financial % (rent basis) | Both reported |
| **Vacancy Types** | Physical vs. Economic | Structural vs. Frictional | Categorized |
| **Reporting Period** | Point-in-time | Average over period | Both options |
| **Benchmarks** | Market comparison | Peer group | Regional averages |

### 2.2 Professional Visualization References

**JLL Property Dashboards**:
- Heat maps for geographic vacancy concentration
- Waterfall charts showing vacancy changes
- Status badges for unit marketing phase

**CBRE Occupancy Analytics**:
- Occupancy gauge charts with zone coloring
- Time-series trend with moving averages
- Vacancy aging analysis (0-30, 31-90, 91-180, 180+ days)

**Cushman & Wakefield**:
- Traffic light system for action priority
- Leasing funnel visualization
- Market rent benchmarking overlay

### 2.3 Applied Best Practices

- **Dual occupancy metrics**: Physical (area) and Economic (rent-weighted)
- **Vacancy aging buckets**: Immediate action triggers
- **Opportunity cost**: Clear display of potential rent loss
- **Trend indicators**: 12-month rolling occupancy
- **Action status tracking**: Marketing/Viewing/Negotiation phases

---

## 3. Brand-Aligned Visual Design

### 3.1 Color Palette Application

```
PRIMARY COLORS (Corporate Identity):
├── Slate Gray (#5D6468) .......... Chart accents, occupied areas
├── Corporate Black (#1A1A1A) ..... Titles, key figures
└── White (#FFFFFF) ............... Background, cards

SEMANTIC COLORS (Occupancy Status):
├── Emerald (#059669) ............. High occupancy (>95%)
├── Amber (#D97706) ............... Medium occupancy (85-95%)
├── Crimson (#DC2626) ............. Low occupancy (<85%)
└── Light Gray (#9CA3AF) .......... Vacant area representation

STATUS COLORS (Leasing Progress):
├── Royal Blue (#2563EB) .......... Under offer
├── Purple (#7C3AED) .............. In negotiation
├── Teal (#0891B2) ................ Marketing active
└── Soft Gray (#E5E7EB) ........... Not marketed
```

### 3.2 Occupancy-Specific Visual Elements

**Stacked Bar Pattern**:
- Occupied portion: Slate Gray (#5D6468) - solid
- Vacant portion: Light pattern fill (#E5E7EB with diagonal lines)
- Creates clear visual separation

**Gauge Styling**:
- Target zone: Emerald band at 95-100%
- Warning zone: Amber band at 85-95%
- Critical zone: Crimson band at 0-85%
- Needle: Corporate Black
- Background arc: Light Gray

**Trend Indicators**:
- Upward trend: Emerald with ▲
- Stable: Amber with ●
- Downward trend: Crimson with ▼

---

## 4. Page Layout Specification

### 4.1 Visual Wireframe

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ HEADER BAR ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │
│  VACANCY & OCCUPANCY ANALYSIS              [Date Selector]  [Show: All Units ▼] │
├──────────────────────────────────────────────────────────────────────────────────┤
│ ┌─ FILTER BAR ─────────────────────────────────────────────────────────────────┐ │
│ │ [Fund ▼]  [Asset ▼]  [Unit Type ▼]  [Marketing Status ▼]  [Days Vacant: ▓▓] │ │
│ └───────────────────────────────────────────────────────────────────────────────┘ │
├────────┬────────┬────────┬────────┬────────┬─────────────────────────────────────┤
│        │        │        │        │        │                                     │
│  HERO  │  HERO  │  HERO  │  HERO  │  HERO  │           HERO KPI 6                │
│ KPI 1  │ KPI 2  │ KPI 3  │ KPI 4  │ KPI 5  │        (Wider - Trend)              │
│        │        │        │        │        │                                     │
├────────┴────────┴────────┴────────┴────────┴─────────────────────────────────────┤
│                                                                                   │
│  ┌────────────────────────────────────────────────────────────────────────────┐  │
│  │                                                                             │  │
│  │           OCCUPANCY BY ASSET - 100% STACKED BAR CHART                      │  │
│  │                     (Full width, primary visualization)                      │  │
│  │                                                                             │  │
│  │   Asset Alpha    │████████████████████████████████████████│░░░│ 97%        │  │
│  │   Asset Beta     │█████████████████████████████████│░░░░░░░░░│ 88%        │  │
│  │   Asset Gamma    │██████████████████████████│░░░░░░░░░░░░░░░│ 76%  ⚠      │  │
│  │   Asset Delta    │████████████████████████████████████████████│ 100%      │  │
│  │                                                                             │  │
│  └────────────────────────────────────────────────────────────────────────────┘  │
│                                                                                   │
│  ┌─────────────────────────────────┐  ┌─────────────────────────────────────────┐│
│  │                                 │  │                                         ││
│  │  VACANCY AGING DISTRIBUTION    │  │     OCCUPANCY TREND (12 MONTHS)         ││
│  │        (Donut Chart)           │  │          (Area Chart)                   ││
│  │                                 │  │                                         ││
│  │      ┌─────────────┐           │  │  100%┌──────────────────────────────┐   ││
│  │     /  ░░░░░░░░░░░  \          │  │      │     ___                     │   ││
│  │    │   0-30 days    │          │  │   95%│____/   \____/\____/\___     │   ││
│  │    │    (Green)     │          │  │      │                      \_    │   ││
│  │     \   31-90 days /           │  │   90%│                        \_  │   ││
│  │      \   (Amber)  /            │  │      │                          \ │   ││
│  │       └─────────┘              │  │   85%└──────────────────────────────┘   ││
│  │       91+ days (Red)           │  │       J  F  M  A  M  J  J  A  S  O  N  D ││
│  │                                 │  │       ── Physical ─ ─ Target (95%)     ││
│  └─────────────────────────────────┘  └─────────────────────────────────────────┘│
│                                                                                   │
│  ┌─────────────────────────────────┐  ┌─────────────────────────────────────────┐│
│  │                                 │  │                                         ││
│  │  VACANCY BY UNIT TYPE          │  │     POTENTIAL RENT BY ASSET             ││
│  │     (Horizontal Bar)           │  │        (Horizontal Bar)                  ││
│  │                                 │  │                                         ││
│  │  Office   ████████████  2,450  │  │  Asset Gamma   ████████████████  €185K  ││
│  │  Retail   ██████  1,200        │  │  Asset Beta    ██████████  €98K         ││
│  │  Storage  ███  580             │  │  Asset Epsilon ████████  €72K           ││
│  │  Parking  ██  320              │  │  Asset Delta   ██  €15K                 ││
│  │                                 │  │                                         ││
│  └─────────────────────────────────┘  └─────────────────────────────────────────┘│
│                                                                                   │
├──────────────────────────────────────────────────────────────────────────────────┤
│  VACANT UNITS DETAIL                                    [Export ▼] [Sort By ▼]  │
│  ┌────────────────────────────────────────────────────────────────────────────┐  │
│  │ Priority│ Asset   │ Unit  │ Floor│ Type  │ Area  │ Days │Pot.Rent│ Status │  │
│  ├─────────┼─────────┼───────┼──────┼───────┼───────┼──────┼────────┼────────┤  │
│  │  ●      │ Gamma   │ 301   │  3   │ Office│ 450 m²│ 185  │ €135K  │ Active │  │
│  │  ●      │ Gamma   │ 302   │  3   │ Office│ 380 m²│ 142  │ €114K  │ Viewing│  │
│  │  ●      │ Beta    │ 105   │  1   │ Retail│ 220 m²│  67  │  €77K  │ Offer  │  │
│  │  ○      │ Epsilon │ A-12  │ GF   │Storage│  95 m²│  23  │  €19K  │ New    │  │
│  │  ○      │ Alpha   │ P-45  │ -2   │Parking│  15 m²│  12  │   €3K  │ Not Mkt│  │
│  └────────────────────────────────────────────────────────────────────────────┘  │
│  ● Priority (>90 days or >€50K)  ○ Standard                    Showing 28 units  │
└──────────────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Component Dimensions (1280 × 720 canvas)

| Component | Position (X, Y) | Size (W × H) | Notes |
|-----------|-----------------|--------------|-------|
| Header Bar | 0, 0 | 1280 × 48 | Fixed |
| Filter Bar | 24, 56 | 1232 × 40 | 5 slicers |
| KPI Card 1-5 | 24-608, 104 | 112 × 88 each | 16px gaps |
| KPI Card 6 | 736, 104 | 520 × 88 | Trend sparkline |
| Occupancy Bar | 24, 200 | 1232 × 140 | Primary visual |
| Donut Chart | 24, 348 | 300 × 180 | Vacancy aging |
| Trend Chart | 340, 348 | 440 × 180 | 12-month line |
| Unit Type Bar | 24, 536 | 300 × 160 | Horizontal |
| Potential Rent | 340, 536 | 440 × 160 | Horizontal |
| Detail Table | 796, 348 | 460 × 348 | Full right side |
| Footer Status | 24, 696 | 1232 × 24 | Legend & counts |

---

## 5. Hero KPI Cards

### 5.1 KPI Specifications

| # | KPI Name | Measure | Format | Threshold Logic | Card Color |
|---|----------|---------|--------|-----------------|------------|
| 1 | **Physical Occupancy** | `[Occupancy Rate %]` | `0.0%` | ≥95%: Emerald, 85-95%: Amber, <85%: Crimson | Dynamic |
| 2 | **Vacant Area** | `[Vacant Area (sqm)]` | `#,##0 sqm` | >10% of total: Crimson, 5-10%: Amber, <5%: Emerald | Dynamic |
| 3 | **Vacant Units** | `[Count Vacant Units]` | `#,##0` | Static Slate | Static |
| 4 | **Potential Rent** | `[Potential Rent (€)]` | `€#,##0K` | >€500K: Crimson highlight | Static |
| 5 | **Avg Vacancy Days** | `[Avg Vacancy Duration]` | `#,##0 days` | >180: Crimson, 90-180: Amber, <90: Emerald | Dynamic |
| 6 | **Occupancy Trend** | `[Occupancy Trend 12M]` | Sparkline + ▲/▼ | Improving/Declining indicator | Trend line |

### 5.2 KPI Card Visual Design

```
┌─────────────────────────────────────────┐
│  92.3%                             [●]  │  ← Color dot (Amber)
│  ┌─────────────────────────────────┐   │
│  │     ▲ +1.2% vs LY              │   │  ← Delta indicator
│  └─────────────────────────────────┘   │
│  Physical Occupancy                     │  ← Label (11px, gray)
│  vs. 95% target                         │  ← Sublabel (10px, light gray)
└─────────────────────────────────────────┘
```

### 5.3 Trend KPI Card (KPI 6 - Extended)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  OCCUPANCY TREND                                                    ▲ +2.1% │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │      _____     _____                                                │   │
│  │  ___/     \___/     \___/\_______                         92.3%    │   │
│  │                                                                      │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│  J    F    M    A    M    J    J    A    S    O    N    D               Now │
│  ─── Physical Occupancy   ─ ─ ─ Target (95%)                                │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 6. Chart Specifications

### 6.1 Occupancy by Asset (100% Stacked Bar)

**Purpose**: Compare occupancy rates across all assets with visual emphasis on problem areas.

**Configuration**:

| Property | Setting |
|----------|---------|
| Chart Type | 100% Stacked Bar Chart |
| Axis (Y) | `Ref_Assets[Asset Name]` sorted by occupancy % ASC |
| Values | `[Occupied Area (sqm)]`, `[Vacant Area (sqm)]` |
| Data Labels | Show percentage at end of each bar |
| Legend | Bottom: "Occupied" / "Vacant" |

**Conditional Formatting**:
- Assets with <85% occupancy: Red warning icon (⚠) after bar
- Assets with <90% occupancy: Amber background on row
- 100% occupied assets: Green checkmark (✓)

**Color Scheme**:
```
Occupied Segment: #5D6468 (Slate Gray)
Vacant Segment:   #E5E7EB (Light Gray with diagonal pattern)
Bar Border:       #FFFFFF (White, 1px separator)
```

**Interactivity**:
- Click to filter all other visuals
- Tooltip shows: Asset Name, Occupied sqm, Vacant sqm, Occupancy %, Days since last move-in

### 6.2 Vacancy Aging Distribution (Donut Chart)

**Purpose**: Categorize vacant units by duration to prioritize leasing efforts.

**Configuration**:

| Property | Setting |
|----------|---------|
| Chart Type | Donut Chart |
| Values | `[Vacant Area (sqm)]` |
| Legend | `[Vacancy Age Bucket]` |
| Inner Radius | 60% |
| Center Label | Total Vacant sqm |

**Age Buckets**:

| Bucket | Days | Color | Action Level |
|--------|------|-------|--------------|
| New Vacancy | 0-30 | Emerald #059669 | Monitor |
| Short-term | 31-90 | Amber #D97706 | Active marketing |
| Medium-term | 91-180 | Orange #EA580C | Review rent/fit-out |
| Long-term | 181+ | Crimson #DC2626 | Urgent intervention |

**Interactivity**:
- Click segment to filter table to that age bucket
- Hover shows: Bucket name, sqm, % of total vacant, unit count

### 6.3 Occupancy Trend (Area Chart)

**Purpose**: Show 12-month occupancy evolution with target reference.

**Configuration**:

| Property | Setting |
|----------|---------|
| Chart Type | Area Chart |
| X-Axis | Month (Jan-Dec or rolling 12M) |
| Y-Axis | Occupancy Rate % (range: 80-100%) |
| Line 1 | `[Occupancy Rate %]` - Slate Gray solid |
| Line 2 | Target 95% - Dashed line (#9CA3AF) |
| Fill | Gradient from Slate Gray to transparent |

**Axis Configuration**:
- Y-axis minimum: 80% (to amplify variance visibility)
- Y-axis gridlines: 5% intervals
- X-axis: Month abbreviations

**Annotations**:
- Mark significant events (major move-out, new asset acquisition)
- Show period average as horizontal reference

### 6.4 Vacancy by Unit Type (Horizontal Bar)

**Purpose**: Identify which space types have highest vacancy concentration.

**Configuration**:

| Property | Setting |
|----------|---------|
| Chart Type | Horizontal Bar |
| Axis (Y) | `Ref_Units[Unit Rental Type]` |
| Values | `[Vacant Area (sqm)]` |
| Sort | Descending by sqm |
| Data Labels | sqm values at end of bars |

**Color Logic**:
- All bars: Slate Gray (#5D6468)
- Bar with highest vacancy: Crimson (#DC2626) highlight

### 6.5 Potential Rent by Asset (Horizontal Bar)

**Purpose**: Quantify the financial impact of vacancy by asset.

**Configuration**:

| Property | Setting |
|----------|---------|
| Chart Type | Horizontal Bar |
| Axis (Y) | `Ref_Assets[Asset Name]` |
| Values | `[Potential Rent (€)]` |
| Sort | Descending by potential rent |
| Data Labels | €K format |

**Color Logic**:
- Standard: Navy Blue (#1E3A5F)
- Top 3 by potential: Crimson (#DC2626) - highlights urgency

---

## 7. Detail Table Specification

### 7.1 Column Configuration

| # | Column Name | Source | Format | Width | Alignment | Conditional Formatting |
|---|-------------|--------|--------|-------|-----------|------------------------|
| 1 | Priority | `[Vacancy Priority Flag]` | ●/○ icon | 60px | Center | ● Red if priority |
| 2 | Asset | `Ref_Assets[Asset Name]` | Text | 120px | Left | — |
| 3 | Unit | `Ref_Units[Unit Code]` | Text | 80px | Left | — |
| 4 | Floor | `Ref_Units[Floor Code]` | Text | 60px | Center | — |
| 5 | Type | `Ref_Units[Unit Rental Type]` | Text | 80px | Left | — |
| 6 | Area (sqm) | `[Vacant Area (sqm)]` | #,##0 | 80px | Right | — |
| 7 | Days Vacant | `[Days Vacant]` | #,##0 | 70px | Right | ≥180: Red BG |
| 8 | Potential Rent | `[Unit Potential Rent (€)]` | €#,##0K | 100px | Right | ≥€100K: Bold |
| 9 | Status | `[Marketing Status]` | Badge | 90px | Center | Color-coded badge |
| 10 | Last Tenant | `[Last Tenant Name]` | Text | 120px | Left | — |
| 11 | Move-Out | `[Last Move Out Date]` | dd-MMM-yy | 90px | Center | — |

### 7.2 Marketing Status Badges

| Status | Badge Color | Background | Text |
|--------|-------------|------------|------|
| Under Offer | Royal Blue #2563EB | Blue-100 | White |
| In Negotiation | Purple #7C3AED | Purple-100 | White |
| Viewing Scheduled | Teal #0891B2 | Teal-100 | White |
| Active Marketing | Amber #D97706 | Amber-100 | Black |
| Preparing | Slate #5D6468 | Gray-100 | White |
| Not Marketed | Light Gray #9CA3AF | Gray-50 | Gray-600 |

### 7.3 Table Sorting & Filtering

**Default Sort**: Days Vacant (Descending) - shows longest vacancies first

**Quick Filters**:
- Priority only (● items)
- By status dropdown
- By days vacant range

**Row Highlighting**:
- Rows with Days Vacant ≥ 180: Light red background (#FEE2E2)
- Rows with Potential Rent ≥ €100K: Bold text

---

## 8. Slicer & Filter Configuration

### 8.1 Slicer Specifications

| Slicer | Field | Type | Default | Position |
|--------|-------|------|---------|----------|
| **Fund** | `Ref_Legal_Entities[Fund]` | Dropdown | All | Left |
| **Asset** | `Ref_Assets[Asset Name]` | Multi-select | All | Left-center |
| **Unit Type** | `Ref_Units[Unit Rental Type]` | Multi-select | All | Center |
| **Marketing Status** | `[Marketing Status]` | Multi-select | All | Right-center |
| **Days Vacant** | `[Days Vacant]` | Range slider | 0-365 | Right |

### 8.2 Cross-Filter Behavior

| Source Visual | Target Visuals | Behavior |
|---------------|----------------|----------|
| Occupancy Bar | All | Highlight + Filter |
| Aging Donut | Table, Bars | Filter |
| Unit Type Bar | Table, Potential Rent | Filter |
| Trend Chart | None | Isolated (time series) |
| Detail Table | All | Bidirectional highlight |

---

## 9. DAX Measures

### 9.1 Core Vacancy Measures

```dax
// ============================================================
// Vacant Area (sqm)
// Purpose: Total area of vacant units at report date
// Dependencies: Is_Selected_lease_measure, Ref_Leases
// ============================================================
Vacant Area (sqm) =
VAR _Date = [_ctx_Date]
RETURN
CALCULATE(
    [Rentable area (sqm)],
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] = "VACANCY"
    )
)

// ============================================================
// Occupied Area (sqm)
// Purpose: Total area of occupied units at report date
// Dependencies: Is_Selected_lease_measure, Ref_Leases
// ============================================================
Occupied Area (sqm) =
VAR _Date = [_ctx_Date]
RETURN
CALCULATE(
    [Rentable area (sqm)],
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] <> "VACANCY"
    )
)

// ============================================================
// Occupancy Rate %
// Purpose: Physical occupancy rate (area-based)
// Formula: Occupied Area / Total Rentable Area
// ============================================================
Occupancy Rate % =
VAR _TotalArea = [Rentable area (sqm)]
VAR _OccupiedArea = [Occupied Area (sqm)]
RETURN
DIVIDE(_OccupiedArea, _TotalArea, BLANK())

// ============================================================
// Vacancy Rate %
// Purpose: Physical vacancy rate (area-based)
// Formula: Vacant Area / Total Rentable Area
// ============================================================
Vacancy Rate % =
VAR _TotalArea = [Rentable area (sqm)]
VAR _VacantArea = [Vacant Area (sqm)]
RETURN
DIVIDE(_VacantArea, _TotalArea, 0)

// ============================================================
// Count Vacant Units
// Purpose: Number of distinct vacant units
// Dependencies: Is_Selected_lease_measure
// ============================================================
Count Vacant Units =
CALCULATE(
    DISTINCTCOUNT(Ref_Units[Prop_Unit_Code]),
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] = "VACANCY"
    )
)

// ============================================================
// Count Occupied Units
// Purpose: Number of distinct occupied units
// Dependencies: Is_Selected_lease_measure
// ============================================================
Count Occupied Units =
CALCULATE(
    DISTINCTCOUNT(Ref_Units[Prop_Unit_Code]),
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] <> "VACANCY"
    )
)
```

### 9.2 Potential Rent & Duration Measures

```dax
// ============================================================
// Potential Rent (€)
// Purpose: Estimated annual rent from vacant space
// Logic: Uses average rent PSM from occupied space
// ============================================================
Potential Rent (€) =
VAR _AvgRentPSM =
    CALCULATE(
        DIVIDE(
            [Annual Rent (€/year)],
            [Rentable area (sqm)],
            0
        ),
        FILTER(
            ALL(Ref_Leases),
            [Is_Selected_lease_measure] = 1 &&
            Ref_Leases[Lease Name] <> "VACANCY"
        )
    )
VAR _VacantSqm = [Vacant Area (sqm)]
RETURN
_AvgRentPSM * _VacantSqm

// ============================================================
// Unit Potential Rent (€)
// Purpose: Estimated rent for a specific vacant unit
// Use: Detail table column
// ============================================================
Unit Potential Rent (€) =
VAR _UnitArea = SELECTEDVALUE(Ref_Units[Contracted Area], 0)
VAR _UnitType = SELECTEDVALUE(Ref_Units[Unit Rental Type])
VAR _AssetCode = SELECTEDVALUE(Ref_Assets[Asset Code])
VAR _AvgRentPSM =
    CALCULATE(
        DIVIDE([Annual Rent (€/year)], [Rentable area (sqm)], 0),
        FILTER(
            ALL(Ref_Leases),
            [Is_Selected_lease_measure] = 1 &&
            Ref_Leases[Lease Name] <> "VACANCY" &&
            Ref_Leases[Unit Rental_Type] = _UnitType
        ),
        Ref_Assets[Asset Code] = _AssetCode
    )
RETURN
_UnitArea * _AvgRentPSM

// ============================================================
// Avg Vacancy Duration (days)
// Purpose: Average days units have been vacant
// Dependencies: Requires vacancy start date in data
// ============================================================
Avg Vacancy Duration =
AVERAGEX(
    FILTER(
        Ref_Leases,
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] = "VACANCY"
    ),
    DATEDIFF(Ref_Leases[Lease_Start_Date], TODAY(), DAY)
)

// ============================================================
// Days Vacant
// Purpose: Days since vacancy started for current unit
// Use: Detail table, conditional formatting
// ============================================================
Days Vacant =
VAR _VacancyStart = SELECTEDVALUE(Ref_Leases[Lease_Start_Date])
RETURN
IF(
    SELECTEDVALUE(Ref_Leases[Lease Name]) = "VACANCY",
    DATEDIFF(_VacancyStart, TODAY(), DAY),
    BLANK()
)

// ============================================================
// Max Vacancy Duration (days)
// Purpose: Longest individual vacancy duration
// Use: Highlight most critical vacancy
// ============================================================
Max Vacancy Duration =
MAXX(
    FILTER(
        Ref_Leases,
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] = "VACANCY"
    ),
    DATEDIFF(Ref_Leases[Lease_Start_Date], TODAY(), DAY)
)
```

### 9.3 Vacancy Aging & Trend Measures

```dax
// ============================================================
// Vacancy Age Bucket
// Purpose: Categorize vacancy by duration
// Output: Text bucket for donut chart
// ============================================================
Vacancy Age Bucket =
VAR _DaysVacant = [Days Vacant]
RETURN
SWITCH(
    TRUE(),
    ISBLANK(_DaysVacant), BLANK(),
    _DaysVacant <= 30, "0-30 days",
    _DaysVacant <= 90, "31-90 days",
    _DaysVacant <= 180, "91-180 days",
    "181+ days"
)

// ============================================================
// Vacant Area by Age Bucket
// Purpose: sqm in each aging bucket
// Use: Donut chart values
// ============================================================
Vacant Area 0-30 Days =
CALCULATE(
    [Vacant Area (sqm)],
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] = "VACANCY" &&
        DATEDIFF(Ref_Leases[Lease_Start_Date], TODAY(), DAY) <= 30
    )
)

Vacant Area 31-90 Days =
CALCULATE(
    [Vacant Area (sqm)],
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] = "VACANCY" &&
        DATEDIFF(Ref_Leases[Lease_Start_Date], TODAY(), DAY) > 30 &&
        DATEDIFF(Ref_Leases[Lease_Start_Date], TODAY(), DAY) <= 90
    )
)

Vacant Area 91-180 Days =
CALCULATE(
    [Vacant Area (sqm)],
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] = "VACANCY" &&
        DATEDIFF(Ref_Leases[Lease_Start_Date], TODAY(), DAY) > 90 &&
        DATEDIFF(Ref_Leases[Lease_Start_Date], TODAY(), DAY) <= 180
    )
)

Vacant Area 181+ Days =
CALCULATE(
    [Vacant Area (sqm)],
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] = "VACANCY" &&
        DATEDIFF(Ref_Leases[Lease_Start_Date], TODAY(), DAY) > 180
    )
)

// ============================================================
// Occupancy Rate at Date
// Purpose: Calculate occupancy for any given date
// Use: Trend chart, historical analysis
// ============================================================
Occupancy Rate at Date =
VAR _SelectedDate = SELECTEDVALUE(Fact_Calendar[Date], TODAY())
VAR _TotalArea =
    CALCULATE(
        [Rentable area (sqm)],
        TREATAS({_SelectedDate}, Fact_Calendar[Date])
    )
VAR _VacantArea =
    CALCULATE(
        [Rentable area (sqm)],
        FILTER(
            ALL(Ref_Leases),
            [Is_Selected_lease_measure] = 1 &&
            Ref_Leases[Lease Name] = "VACANCY"
        ),
        TREATAS({_SelectedDate}, Fact_Calendar[Date])
    )
RETURN
DIVIDE(_TotalArea - _VacantArea, _TotalArea, BLANK())

// ============================================================
// Occupancy Trend 12M (Sparkline Data)
// Purpose: Generate 12-month occupancy series
// Note: Returns table for sparkline visual
// ============================================================
Occupancy Trend 12M =
VAR _Today = TODAY()
VAR _12MonthsAgo = EDATE(_Today, -11)
RETURN
CALCULATE(
    [Occupancy Rate %],
    FILTER(
        ALL(Fact_Calendar),
        Fact_Calendar[Date] >= _12MonthsAgo &&
        Fact_Calendar[Date] <= _Today
    )
)

// ============================================================
// Occupancy YoY Change
// Purpose: Compare current occupancy to same period last year
// ============================================================
Occupancy YoY Change =
VAR _CurrentOccupancy = [Occupancy Rate %]
VAR _PYOccupancy =
    CALCULATE(
        [Occupancy Rate %],
        DATEADD(Fact_Calendar[Date], -1, YEAR)
    )
RETURN
_CurrentOccupancy - _PYOccupancy
```

### 9.4 Priority & Status Measures

```dax
// ============================================================
// Vacancy Priority Flag
// Purpose: Identify high-priority vacancies
// Logic: >90 days OR >€50K potential rent
// ============================================================
Vacancy Priority Flag =
VAR _DaysVacant = [Days Vacant]
VAR _PotentialRent = [Unit Potential Rent (€)]
RETURN
IF(
    _DaysVacant >= 90 || _PotentialRent >= 50000,
    "●",  // High priority
    "○"   // Standard
)

// ============================================================
// Vacancy Status Narrative
// Purpose: Generate action-oriented status text
// Use: Smart narrative component
// ============================================================
Vacancy Status Narrative =
VAR _OccupancyRate = [Occupancy Rate %]
VAR _VacantUnits = [Count Vacant Units]
VAR _PotentialRent = [Potential Rent (€)]
VAR _AvgDays = [Avg Vacancy Duration]
VAR _Status =
    SWITCH(
        TRUE(),
        _OccupancyRate >= 0.95, "HEALTHY",
        _OccupancyRate >= 0.85, "ATTENTION",
        "CRITICAL"
    )
RETURN
SWITCH(
    _Status,
    "HEALTHY",
        FORMAT(_OccupancyRate, "0.0%") & " occupancy is on target. " &
        FORMAT(_VacantUnits, "#,##0") & " units available representing " &
        FORMAT(_PotentialRent, "€#,##0") & " potential income.",
    "ATTENTION",
        "Occupancy at " & FORMAT(_OccupancyRate, "0.0%") & " requires monitoring. " &
        FORMAT(_VacantUnits, "#,##0") & " vacant units (" & FORMAT(_AvgDays, "#,##0") &
        " days avg). Potential rent: " & FORMAT(_PotentialRent, "€#,##0") & ".",
    "CRITICAL",
        "⚠ CRITICAL: Occupancy at " & FORMAT(_OccupancyRate, "0.0%") &
        " is below threshold. Immediate leasing action required on " &
        FORMAT(_VacantUnits, "#,##0") & " units. Monthly income loss: " &
        FORMAT(_PotentialRent / 12, "€#,##0") & "."
)

// ============================================================
// Occupancy Status Color
// Purpose: Return color code for conditional formatting
// ============================================================
Occupancy Status Color =
VAR _Rate = [Occupancy Rate %]
RETURN
SWITCH(
    TRUE(),
    _Rate >= 0.95, "#059669",  // Emerald
    _Rate >= 0.85, "#D97706",  // Amber
    "#DC2626"                   // Crimson
)

// ============================================================
// Vacancy Days Color
// Purpose: Color code for days vacant column
// ============================================================
Vacancy Days Color =
VAR _Days = [Days Vacant]
RETURN
SWITCH(
    TRUE(),
    _Days >= 180, "#DC2626",   // Crimson - Critical
    _Days >= 90, "#D97706",    // Amber - Warning
    "#059669"                   // Emerald - OK
)
```

---

## 10. Data Storytelling Elements

### 10.1 Smart Narrative Configuration

**Template Structure**:
```
[STATUS INDICATOR] Portfolio occupancy is at [OCCUPANCY%],
[CONTEXT: above/below/at] target. [VACANT_UNITS] units
([VACANT_SQM] sqm) are currently available, representing
[POTENTIAL_RENT] in annual potential income.
[ACTION_STATEMENT based on status]
```

**Example Outputs**:

| Status | Narrative |
|--------|-----------|
| **Healthy** | "✓ Portfolio occupancy is at 96.2%, exceeding the 95% target. 12 units (1,850 sqm) are available, representing €425K in annual potential income. Continue active marketing for new lettings." |
| **Attention** | "⚠ Portfolio occupancy at 89.5% is below target. 28 units (4,200 sqm) are vacant, with €890K annual income at risk. Average vacancy duration of 95 days suggests pricing review needed." |
| **Critical** | "🔴 ALERT: Occupancy at 78.3% requires immediate intervention. 45 units (8,500 sqm) vacant for 142 days average. Monthly income loss exceeds €150K. Recommend emergency leasing strategy." |

### 10.2 Tooltip Enhancements

**Asset Bar Tooltip**:
```
┌─────────────────────────────────────┐
│  Asset Gamma                        │
│  ─────────────────────────────────  │
│  Occupied:    12,450 sqm  (76%)    │
│  Vacant:       3,890 sqm  (24%)    │
│  ─────────────────────────────────  │
│  Vacant Units:     8               │
│  Avg Days Vacant:  127             │
│  Potential Rent:   €185K/year      │
│  ─────────────────────────────────  │
│  ⚠ Requires leasing attention      │
└─────────────────────────────────────┘
```

**Donut Segment Tooltip**:
```
┌─────────────────────────────────────┐
│  91-180 Days Vacant                 │
│  ─────────────────────────────────  │
│  Area:          2,340 sqm          │
│  % of Vacancy:  34%                │
│  Units:         6                  │
│  Potential Rent: €312K             │
│  ─────────────────────────────────  │
│  Action: Review asking rent        │
└─────────────────────────────────────┘
```

### 10.3 Insight Annotations

| Trigger Condition | Annotation Text | Visual Placement |
|-------------------|-----------------|------------------|
| Asset <85% occupied | "⚠ Critical occupancy" | Next to asset bar |
| Any unit >180 days | "Long-term vacancy" | Table row highlight |
| Potential rent >€500K | "Significant income opportunity" | KPI card banner |
| Trend declining 3+ months | "Negative trend detected" | Trend chart annotation |
| All assets >95% | "Target achieved ✓" | Header banner |

---

## 11. Interactivity & Drill-Through

### 11.1 Cross-Filtering Matrix

| Action | Source | Affected Visuals |
|--------|--------|------------------|
| Click asset bar | Occupancy by Asset | All except Trend |
| Click aging segment | Donut Chart | Table, Bars |
| Click unit type | Unit Type Bar | Table, Potential Rent |
| Click table row | Detail Table | All visuals highlight |
| Adjust days slider | Days Vacant Slicer | All visuals |

### 11.2 Drill-Through Configuration

**From**: Occupancy by Asset bar or Detail Table
**To**: Unit Detail Page (if available)

**Pass-through fields**:
- Asset Code
- Unit Code (if from table)
- Date context

### 11.3 Bookmark Navigation

| Bookmark | Purpose | Filters Applied |
|----------|---------|-----------------|
| All Units | Default view | None |
| Vacant Only | Focus on vacancies | Lease Name = "VACANCY" |
| Critical Only | Priority items | Days Vacant ≥ 90 |
| By Country | Geographic view | Country slicer visible |
| Executive Summary | KPIs + Trend only | Visuals minimized |

---

## 12. Mobile Layout

### 12.1 Phone Layout (Portrait)

```
┌────────────────────────────┐
│  VACANCY & OCCUPANCY       │
│  [Date] [Fund ▼]           │
├────────────────────────────┤
│  ┌──────────┬───────────┐  │
│  │  92.3%   │  3,450    │  │
│  │ Occupancy│ Vacant sqm│  │
│  └──────────┴───────────┘  │
│  ┌──────────┬───────────┐  │
│  │   28     │  €185K    │  │
│  │  Units   │ Potential │  │
│  └──────────┴───────────┘  │
├────────────────────────────┤
│  OCCUPANCY BY ASSET        │
│  ┌────────────────────────┐│
│  │ Alpha  █████████░░ 97% ││
│  │ Beta   ████████░░░ 88% ││
│  │ Gamma  ██████░░░░░ 76% ││
│  │ Delta  ██████████ 100% ││
│  └────────────────────────┘│
├────────────────────────────┤
│  TREND (12M Sparkline)     │
│  ┌────────────────────────┐│
│  │    ___/\___/\___       ││
│  └────────────────────────┘│
├────────────────────────────┤
│  TOP 5 VACANT UNITS        │
│  ┌────────────────────────┐│
│  │ Gamma 301  │ 185d │●   ││
│  │ Gamma 302  │ 142d │●   ││
│  │ Beta  105  │  67d │○   ││
│  │ ...                    ││
│  └────────────────────────┘│
└────────────────────────────┘
```

### 12.2 Tablet Layout (Landscape)

Similar to desktop but with:
- 2-column KPI layout
- Stacked charts (2 per row)
- Scrollable table

---

## 13. Export Configuration

### 13.1 Excel Export Template

**Worksheet 1: Summary**
| Metric | Value |
|--------|-------|
| Report Date | [Date] |
| Portfolio Occupancy | [%] |
| Total Area | [sqm] |
| Occupied Area | [sqm] |
| Vacant Area | [sqm] |
| Vacant Units | [#] |
| Potential Rent | [€] |
| Avg Vacancy Duration | [days] |

**Worksheet 2: By Asset**
- Asset Name, Occupied sqm, Vacant sqm, Occupancy %, Potential Rent

**Worksheet 3: Vacant Units Detail**
- Full detail table columns

### 13.2 PDF Export

**Page 1**: KPIs + Occupancy Bar + Trend
**Page 2**: Charts + Detail Table (first 20 rows)
**Page 3+**: Remaining table rows if needed

---

## 14. Conditional Formatting Rules

### 14.1 Occupancy Rate Formatting

| Range | Background | Font | Icon |
|-------|------------|------|------|
| ≥ 95% | #DCFCE7 (Green-100) | #059669 | ✓ |
| 85-95% | #FEF3C7 (Amber-100) | #D97706 | ⚠ |
| < 85% | #FEE2E2 (Red-100) | #DC2626 | ✕ |

### 14.2 Days Vacant Formatting

| Range | Background | Font |
|-------|------------|------|
| 0-30 days | None | Standard |
| 31-90 days | #FEF3C7 | #D97706 |
| 91-180 days | #FFEDD5 | #EA580C |
| 181+ days | #FEE2E2 | #DC2626 |

### 14.3 Potential Rent Formatting

| Threshold | Style |
|-----------|-------|
| ≥ €100K | Bold, Navy (#1E3A5F) |
| ≥ €500K | Bold, Crimson (#DC2626), Yellow highlight |

---

## 15. Performance Considerations

### 15.1 Measure Optimization

- **Pre-filtered context**: All vacancy measures filter by `Lease Name = "VACANCY"` early to reduce calculation scope
- **CALCULATE placement**: Use efficient FILTER patterns with single table scans
- **Avoid nested iterations**: Age bucket calculations use direct DATEDIFF instead of nested SUMX

### 15.2 Visual Performance

- **Limit bar chart categories**: Show Top 20 assets by default
- **Paginate table**: 50 rows per page
- **Simplify tooltips**: Calculate on hover, not preload

### 15.3 Refresh Optimization

- No calculated tables for vacancy (all measures)
- Incremental refresh compatible
- Date filters use TREATAS for virtual relationships

---

## 16. Appendix

### 16.1 Measure Dependencies

```
[Occupancy Rate %]
├── [Occupied Area (sqm)]
│   └── [Rentable area (sqm)]
└── [Rentable area (sqm)]

[Potential Rent (€)]
├── [Vacant Area (sqm)]
│   └── [Rentable area (sqm)]
└── [Annual Rent (€/year)]

[Vacancy Status Narrative]
├── [Occupancy Rate %]
├── [Count Vacant Units]
├── [Potential Rent (€)]
└── [Avg Vacancy Duration]
```

### 16.2 Related Reports

| Report | Relationship |
|--------|--------------|
| Report 1: Overview | Source for portfolio-level occupancy KPI |
| Report 2: Lease Expiry | Upcoming expirations become future vacancies |
| Report 4: Rental Income | Vacant units represent potential income |

### 16.3 Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-01-10 | Initial | Base specification |
| 2.0 | 2026-01-15 | Enhanced | Added brand alignment, market benchmarks, storytelling, mobile layouts |

--

*Document generated following Real Estate Brand Style Guide v1.0 and Power BI Dashboard Design Best Practices.*
