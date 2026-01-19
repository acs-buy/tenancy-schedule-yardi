# Report 5: Tenant Concentration & Credit Risk - Enhanced Specification

> **Version**: 2.0 Enhanced
> **Last Updated**: January 15, 2026
> **Brand Alignment**: Real Estate Corporate Identity
> **Theme Reference**: `TENANCY_SCHEDULE_THEME.json`

---

## Executive Summary

This report delivers comprehensive tenant concentration analytics and credit risk assessment for portfolio risk managers, investment committees, and lending institutions. It transforms tenant-level data into actionable risk intelligence, enabling proactive management of counterparty exposure and portfolio diversification.

**Benchmark Standard**: Aligned with INREV Risk Guidelines, Basel III concentration limits, and EPRA Best Practice Recommendations for tenant exposure disclosure.

---

## 1. Business Objective

### 1.1 Purpose Statement

Quantify and visualize tenant concentration risk through multiple lenses: income dependency, geographic distribution, sector diversification, and security coverage. Provide early warning indicators for counterparty risk and support credit-informed asset management decisions.

### 1.2 Target Users & Use Cases

| User Role | Primary Use Case | Review Frequency | Key Actions |
|-----------|------------------|------------------|-------------|
| **Risk Manager** | Portfolio risk assessment | Monthly | Monitor HHI, flag concentrations |
| **Investment Committee** | Acquisition/disposition decisions | Quarterly | Evaluate tenant quality |
| **Fund Manager** | Investor reporting | Quarterly | Prepare INREV disclosures |
| **Lender/Bank** | Covenant monitoring | Quarterly | Assess loan security |
| **Asset Manager** | Tenant relationship strategy | Ongoing | Prioritize key accounts |

### 1.3 Key Business Questions Answered

1. What is my exposure to the largest tenants and does it breach internal limits?
2. How diversified is my tenant base across sectors and geographies?
3. Which tenants represent single-asset dependency risk?
4. What is the quality of security coverage across the portfolio?
5. Are there tenants with insufficient guarantees relative to rent exposure?
6. How does my concentration compare to market benchmarks?
7. What is the credit profile trend over time?

---

## 2. Market Benchmark Analysis

### 2.1 Industry Standards Reference

| Metric | INREV Standard | Basel III Guidance | Institutional Practice |
|--------|----------------|--------------------|-----------------------|
| **Top 10 Tenant Limit** | <50% recommended | Large exposure <25% equity | 30-40% warning threshold |
| **HHI Index** | Report if >2500 | N/A | <1500 = Diversified |
| **Single Tenant Limit** | <20% portfolio | <10% equity | 10-15% internal limit |
| **Security Coverage** | Disclose total | Min 3-month equivalent | 6 months target |

### 2.2 Professional Visualization References

**Blackstone Portfolio Reporting**:
- Pareto charts with cumulative line
- Traffic light risk matrices
- Security waterfall analysis

**PGIM Real Estate**:
- Heatmaps for concentration by geography/sector
- Bubble charts: Rent vs. Security vs. WALT
- Credit rating distribution charts

**LaSalle Investment Management**:
- Top tenant cards with key metrics
- Sector allocation ring charts
- Trend analysis for concentration evolution

### 2.3 Applied Best Practices

- **Multi-dimensional analysis**: By rent, area, units, assets
- **Concentration thresholds**: Clear red/amber/green zones
- **Pareto visualization**: 80/20 rule application
- **Dependency flagging**: Single-asset tenant warnings
- **Credit scoring**: Composite risk assessment
- **Historical tracking**: Concentration trend over time

---

## 3. Brand-Aligned Visual Design

### 3.1 Color Palette Application

```
PRIMARY COLORS (Corporate Identity):
├── Slate Gray (#5D6468) .......... Charts, neutral bars
├── Corporate Black (#1A1A1A) ..... Titles, key figures
└── White (#FFFFFF) ............... Background, cards

RISK GRADIENT (Concentration Levels):
├── Deep Navy (#1E3A5F) ........... Highest concentration (rank 1)
├── Navy Blue (#1E40AF) ........... High concentration (rank 2-3)
├── Royal Blue (#2563EB) .......... Moderate concentration (rank 4-5)
├── Slate Gray (#5D6468) .......... Standard (rank 6-10)
└── Light Gray (#9CA3AF) .......... Others

ALERT COLORS (Risk Status):
├── Crimson (#DC2626) ............. High risk / Breach threshold
├── Amber (#D97706) ............... Medium risk / Warning
├── Emerald (#059669) ............. Low risk / Healthy
└── Royal Blue (#2563EB) .......... Neutral / Information

SECTOR PALETTE (Diversification):
├── Navy Blue (#1E3A5F) ........... Office
├── Teal (#0891B2) ................ Retail
├── Amber (#D97706) ............... Industrial/Logistics
├── Purple (#7C3AED) .............. Hospitality/F&B
├── Emerald (#059669) ............. Residential
└── Slate Gray (#5D6468) .......... Other/Mixed
```

### 3.2 Risk-Specific Visual Elements

**Pareto Bar + Line Pattern**:
- Bars: Navy gradient (darkest = largest tenant)
- Cumulative line: Crimson (#DC2626) for visibility
- Threshold reference: Dashed line at 50%, 80%

**Scatter Plot Styling**:
- X-axis: Rent exposure (€)
- Y-axis: Security coverage (months)
- Bubble size: Rentable area
- Color: Risk score (green/amber/red)
- Quadrant lines: 6-month horizontal, €200K vertical

**Risk Matrix Badges**:
- High Risk: Crimson background, white text
- Medium Risk: Amber background, black text
- Low Risk: Emerald background, white text

---

## 4. Page Layout Specification

### 4.1 Visual Wireframe

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│ ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ HEADER BAR ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ │
│  TENANT CONCENTRATION & CREDIT RISK        [Date Selector]  [Show Top: 10 ▼]    │
├──────────────────────────────────────────────────────────────────────────────────┤
│ ┌─ FILTER BAR ─────────────────────────────────────────────────────────────────┐ │
│ │ [Fund ▼]  [Country ▼]  [Sector ▼]  [Risk Level ▼]  [Min Rent: €____ ─ €____]│ │
│ └───────────────────────────────────────────────────────────────────────────────┘ │
├────────┬────────┬────────┬────────┬────────┬─────────────────────────────────────┤
│        │        │        │        │        │                                     │
│  HERO  │  HERO  │  HERO  │  HERO  │  HERO  │           HERO KPI 6                │
│ KPI 1  │ KPI 2  │ KPI 3  │ KPI 4  │ KPI 5  │        (HHI Gauge)                  │
│        │        │        │        │        │                                     │
├────────┴────────┴────────┴────────┴────────┴─────────────────────────────────────┤
│                                                                                   │
│  ┌────────────────────────────────────────────────────────────────────────────┐  │
│  │                                                                             │  │
│  │           TOP 10 TENANTS - PARETO ANALYSIS                                 │  │
│  │              (Bar Chart with Cumulative Line)                               │  │
│  │                                                                             │  │
│  │  €300K│████│                                                         100%  │  │
│  │       │████│                                                 ────────       │  │
│  │  €200K│████│████│                                    ────────   75%        │  │
│  │       │████│████│████│                     ──────────                       │  │
│  │  €100K│████│████│████│████│████│   ────────                        50%     │  │
│  │       │████│████│████│████│████│████│████│████│████│████│                  │  │
│  │    €0 └────┴────┴────┴────┴────┴────┴────┴────┴────┴────┘           25%    │  │
│  │         T1   T2   T3   T4   T5   T6   T7   T8   T9   T10                   │  │
│  │        ■ Annual Rent (€)   ─ Cumulative %   ┈┈ 50% threshold               │  │
│  └────────────────────────────────────────────────────────────────────────────┘  │
│                                                                                   │
│  ┌─────────────────────────────────┐  ┌─────────────────────────────────────────┐│
│  │                                 │  │                                         ││
│  │    SECTOR DIVERSIFICATION       │  │      SECURITY COVERAGE SCATTER          ││
│  │         (Donut Chart)           │  │           (Bubble Chart)                ││
│  │                                 │  │                                         ││
│  │      ┌──────────────────┐       │  │  12M│           ●                       ││
│  │     /   ██████████████   \      │  │     │       ●       ●                   ││
│  │    │  Office     35%     │      │  │   6M├─────●────●─────●─────────────────││
│  │    │  Retail     28%     │      │  │     │   ●       ●       ●               ││
│  │     \  Industrial 18%   /       │  │   3M│ ●     ●                           ││
│  │      \  Other    19%   /        │  │     │●                                  ││
│  │       └────────────────┘        │  │   0M└─────────────────────────────────  ││
│  │                                 │  │      €0    €100K   €200K   €300K        ││
│  │  ■ Office ■ Retail ■ Industrial │  │      ● Low Risk  ● Medium  ● High       ││
│  └─────────────────────────────────┘  └─────────────────────────────────────────┘│
│                                                                                   │
│  ┌─────────────────────────────────┐  ┌─────────────────────────────────────────┐│
│  │                                 │  │                                         ││
│  │    GEOGRAPHIC CONCENTRATION     │  │      SINGLE-ASSET DEPENDENCY            ││
│  │         (Stacked Bar)           │  │           (Alert Cards)                 ││
│  │                                 │  │                                         ││
│  │  France    │█████████████│ 52%  │  │  ┌─────────────────────────────────┐   ││
│  │  Germany   │████████│ 28%       │  │  │ ⚠ TechInc                       │   ││
│  │  Luxembourg│████│ 12%           │  │  │   1 asset │ €250K │ 10.4%       │   ││
│  │  Spain     │██│ 8%              │  │  └─────────────────────────────────┘   ││
│  │            └─────────────────   │  │  ┌─────────────────────────────────┐   ││
│  │            ■ Top 5  ■ Others    │  │  │ ⚠ RetailMax                     │   ││
│  └─────────────────────────────────┘  │  │   1 asset │ €180K │ 7.5%        │   ││
│                                        │  └─────────────────────────────────┘   ││
│                                        └─────────────────────────────────────────┘│
│                                                                                   │
├──────────────────────────────────────────────────────────────────────────────────┤
│  TENANT RISK MATRIX                                     [Export ▼] [Sort By ▼]  │
│  ┌────────────────────────────────────────────────────────────────────────────┐  │
│  │ #│Tenant    │Sector   │Assets│Units│  Rent  │  %  │Cum %│Security│Cov│Risk│  │
│  ├──┼──────────┼─────────┼──────┼─────┼────────┼─────┼─────┼────────┼───┼────┤  │
│  │ 1│MegaCorp  │ Retail  │  3   │  8  │ €300K  │12.5%│12.5%│  €75K  │3.0│ ●  │  │
│  │ 2│TechInc   │ Office  │  1   │  2  │ €250K  │10.4%│22.9%│  €50K  │2.4│ ●  │  │
│  │ 3│FoodCo    │ F&B     │  5   │ 12  │ €180K  │ 7.5%│30.4%│  €90K  │6.0│ ●  │  │
│  │ 4│LogiTrans │Logistics│  2   │  4  │ €160K  │ 6.7%│37.1%│  €80K  │6.0│ ●  │  │
│  │ 5│ServicePro│ Services│  4   │  9  │ €145K  │ 6.0%│43.1%│  €58K  │4.8│ ●  │  │
│  └────────────────────────────────────────────────────────────────────────────┘  │
│  ● High Risk (>10% or 1 asset)  ● Medium Risk (5-10% or <3M cover)  ● Low Risk  │
└──────────────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Component Dimensions (1280 × 720 canvas)

| Component | Position (X, Y) | Size (W × H) | Notes |
|-----------|-----------------|--------------|-------|
| Header Bar | 0, 0 | 1280 × 48 | Fixed |
| Filter Bar | 24, 56 | 1232 × 40 | 5 slicers |
| KPI Card 1-5 | 24-608, 104 | 112 × 88 each | 16px gaps |
| HHI Gauge | 736, 104 | 520 × 88 | Gauge visual |
| Pareto Chart | 24, 200 | 1232 × 180 | Primary visual |
| Sector Donut | 24, 388 | 300 × 160 | Pie/donut |
| Security Scatter | 340, 388 | 440 × 160 | Bubble chart |
| Geographic Bar | 24, 556 | 300 × 140 | Stacked bar |
| Dependency Cards | 340, 556 | 440 × 140 | Alert cards |
| Risk Matrix | 796, 388 | 460 × 308 | Detail table |

---

## 5. Hero KPI Cards

### 5.1 KPI Specifications

| # | KPI Name | Measure | Format | Threshold Logic | Visual Style |
|---|----------|---------|--------|-----------------|--------------|
| 1 | **Top 1 Tenant** | `[Top 1 Tenant %]` | `0.0%` | ≥15%: Crimson, 10-15%: Amber, <10%: Emerald | Dynamic BG |
| 2 | **Top 5 Tenants** | `[Top 5 Tenants %]` | `0.0%` | ≥40%: Crimson, 30-40%: Amber, <30%: Emerald | Dynamic BG |
| 3 | **Top 10 Tenants** | `[Top 10 Tenants %]` | `0.0%` | ≥60%: Crimson, 50-60%: Amber, <50%: Emerald | Dynamic BG |
| 4 | **Avg Security** | `[Avg Security Coverage]` | `0.0 months` | <3M: Crimson, 3-6M: Amber, ≥6M: Emerald | Dynamic BG |
| 5 | **Distinct Tenants** | `[Count Distinct Tenants]` | `#,##0` | Static Slate | Static |
| 6 | **HHI Index** | `[HHI Concentration]` | Gauge | >2500: Crimson zone, 1500-2500: Amber, <1500: Emerald | Gauge visual |

### 5.2 KPI Card Visual Design

```
┌─────────────────────────────────────────┐
│  12.5%                             [●]  │  ← Risk dot (Amber)
│  ┌─────────────────────────────────┐   │
│  │     MegaCorp (Retail)          │   │  ← Top tenant name
│  └─────────────────────────────────┘   │
│  Top 1 Tenant Exposure                  │  ← Label
│  Limit: 15%                             │  ← Threshold reference
└─────────────────────────────────────────┘
```

### 5.3 HHI Gauge (KPI 6 - Extended)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  CONCENTRATION INDEX (HHI)                                                  │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │           ╭─────────────────────────────────────────╮               │   │
│  │         ╱    LOW     │   MODERATE   │    HIGH      ╲              │   │
│  │        ╱    <1500    │  1500-2500   │    >2500      ╲             │   │
│  │       ╱  ▓▓▓▓▓▓▓▓▓▓▓▓│▓▓▓▓▓▓▓▓▓▓▓▓▓▓│▓▓▓▓▓▓▓▓▓▓▓▓▓▓ ╲            │   │
│  │      │       ●       │               │               │             │   │
│  │       ╲    1,850    ╱                                              │   │
│  │        ╲___________╱                                               │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│  Diversification Level: MODERATE                                           │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 6. Chart Specifications

### 6.1 Top 10 Tenants Pareto Chart

**Purpose**: Visualize tenant concentration with cumulative impact using the Pareto (80/20) principle.

**Configuration**:

| Property | Setting |
|----------|---------|
| Chart Type | Combo Chart (Clustered Column + Line) |
| Axis (X) | `Ref_Leases[Lease Name]` (Top 10 by rent) |
| Column Values | `[Annual Rent (€/year)]` |
| Line Values | `[Tenant Cumulative %]` |
| Secondary Y-Axis | 0-100% for cumulative line |

**Color Gradient** (by rank):
```
Rank 1:  #1E3A5F (Deep Navy)
Rank 2:  #1E40AF (Navy Blue)
Rank 3:  #2563EB (Royal Blue)
Rank 4:  #3B82F6 (Medium Blue)
Rank 5:  #60A5FA (Light Blue)
Rank 6+: #5D6468 (Slate Gray)
```

**Reference Lines**:
- 50% cumulative threshold: Dashed amber line
- 80% cumulative threshold: Dashed crimson line

**Data Labels**:
- Bars: €K values at top
- Line: % values at each point
- Final point: Emphasized with callout

**Interactivity**:
- Click bar to filter all other visuals
- Hover shows: Tenant name, Rent €, % of portfolio, Assets count, WALT

### 6.2 Sector Diversification (Donut Chart)

**Purpose**: Show tenant industry/sector distribution for diversification assessment.

**Configuration**:

| Property | Setting |
|----------|---------|
| Chart Type | Donut Chart |
| Values | `[Annual Rent (€/year)]` |
| Legend | `Ref_Leases[Tenant activity]` |
| Inner Radius | 60% |
| Center Label | "Sector Mix" |

**Sector Color Mapping**:

| Sector | Color | Hex |
|--------|-------|-----|
| Office | Navy Blue | #1E3A5F |
| Retail | Teal | #0891B2 |
| Industrial/Logistics | Amber | #D97706 |
| Hospitality/F&B | Purple | #7C3AED |
| Residential | Emerald | #059669 |
| Financial Services | Royal Blue | #2563EB |
| Healthcare | Pink | #EC4899 |
| Other | Slate Gray | #5D6468 |

**Interactivity**:
- Click segment to filter by sector
- Hover shows: Sector name, Rent €, % of portfolio, Tenant count

### 6.3 Security Coverage Scatter (Bubble Chart)

**Purpose**: Plot rent exposure against security coverage to identify under-protected tenants.

**Configuration**:

| Property | Setting |
|----------|---------|
| Chart Type | Scatter Chart (Bubble) |
| X-Axis | `[Tenant Annual Rent (€)]` |
| Y-Axis | `[Tenant Security Coverage (months)]` |
| Size | `[Tenant Rentable Area (sqm)]` |
| Color | `[Tenant Risk Level]` (categorical) |
| Details | `Ref_Leases[Lease Name]` |

**Axis Configuration**:
- X-axis: €0 to max tenant rent, logarithmic scale option
- Y-axis: 0 to 12+ months, linear scale
- Reference line: 6 months horizontal (target coverage)
- Reference line: €200K vertical (material exposure threshold)

**Quadrant Interpretation**:
```
┌─────────────────┬─────────────────┐
│  LOW RISK       │  MONITOR        │
│  High security  │  High exposure  │
│  Low exposure   │  High security  │
├─────────────────┼─────────────────┤
│  ACCEPTABLE     │  HIGH RISK      │
│  Low security   │  High exposure  │
│  Low exposure   │  Low security   │
└─────────────────┴─────────────────┘
```

**Color Mapping**:
- Low Risk: Emerald (#059669)
- Medium Risk: Amber (#D97706)
- High Risk: Crimson (#DC2626)

### 6.4 Geographic Concentration (Stacked Bar)

**Purpose**: Show country-level concentration with top tenant breakdown.

**Configuration**:

| Property | Setting |
|----------|---------|
| Chart Type | Stacked Horizontal Bar |
| Axis (Y) | `Ref_Assets[Country Name]` |
| Values | `[Annual Rent (€/year)]` segmented by Top 5 / Others |
| Sort | Descending by total rent |
| Data Labels | % at end of bar |

**Segment Colors**:
- Top 5 tenants (aggregated): Navy Blue (#1E3A5F)
- Other tenants: Slate Gray (#5D6468)

### 6.5 Single-Asset Dependency Cards

**Purpose**: Alert cards highlighting tenants with single-asset exposure.

**Card Layout**:
```
┌─────────────────────────────────────────────────────────────────┐
│ ⚠ WARNING: Single-Asset Tenant                                 │
│ ─────────────────────────────────────────────────────────────── │
│ TechInc                                          High Risk ●    │
│ ─────────────────────────────────────────────────────────────── │
│ Assets: 1 (Alpha)  │  Units: 2  │  Area: 1,250 sqm            │
│ Annual Rent: €250K │  % Portfolio: 10.4%                       │
│ Security: €50K (2.4 months)  │  WALT: 3.2 years               │
│ ─────────────────────────────────────────────────────────────── │
│ Next expiry: 15-Mar-2027  │  Sector: Office                    │
└─────────────────────────────────────────────────────────────────┘
```

**Trigger Criteria**:
- Single asset tenants with >5% portfolio rent
- Single asset tenants with WALT <2 years
- Single asset tenants with security <3 months

---

## 7. Detail Table Specification

### 7.1 Column Configuration

| # | Column Name | Source | Format | Width | Alignment | Conditional Formatting |
|---|-------------|--------|--------|-------|-----------|------------------------|
| 1 | Rank | `[Tenant Rent Rank]` | #,##0 | 50px | Center | — |
| 2 | Tenant | `Ref_Leases[Lease Name]` | Text | 130px | Left | — |
| 3 | Sector | `Ref_Leases[Tenant activity]` | Text | 90px | Left | Color dot by sector |
| 4 | Assets | `[Tenant Asset Count]` | #,##0 | 60px | Center | 1 = Red BG |
| 5 | Units | `[Tenant Unit Count]` | #,##0 | 60px | Center | — |
| 6 | Annual Rent | `[Tenant Annual Rent (€)]` | €#,##0K | 90px | Right | — |
| 7 | % Portfolio | `[Tenant % of Portfolio]` | 0.0% | 70px | Right | ≥10%: Red, 5-10%: Amber |
| 8 | Cum % | `[Tenant Cumulative %]` | 0.0% | 70px | Right | ≥50%: Bold |
| 9 | Total Security | `[Tenant Total Security (€)]` | €#,##0K | 90px | Right | — |
| 10 | Coverage | `[Tenant Security Coverage]` | 0.0 M | 70px | Right | <3M: Red, 3-6M: Amber |
| 11 | WALT | `[Tenant WALT (years)]` | 0.0 Y | 60px | Right | <3Y: Amber |
| 12 | Next Expiry | `[Tenant Next Expiry]` | dd-MMM-yy | 90px | Center | <12M: Amber |
| 13 | Risk | `[Tenant Risk Level]` | Badge | 70px | Center | Color-coded badge |

### 7.2 Risk Level Badges

| Level | Badge Color | Criteria |
|-------|-------------|----------|
| High | Crimson #DC2626 | >10% exposure OR single asset with >5% OR security <2M |
| Medium | Amber #D97706 | 5-10% exposure OR security 2-4M OR WALT <2Y |
| Low | Emerald #059669 | <5% exposure AND multi-asset AND security >4M |

### 7.3 Table Features

**Sorting Options**:
- Default: Rent % descending
- Options: Rent €, Security, Coverage, WALT, Assets, Sector

**Row Actions**:
- Click row: Highlight in all visuals
- Right-click: Drill-through to tenant detail page

**Aggregation Row**:
- Bottom row shows: Total Rent, Avg Coverage, Avg WALT, Weighted Risk

---

## 8. Slicer & Filter Configuration

### 8.1 Slicer Specifications

| Slicer | Field | Type | Default | Position |
|--------|-------|------|---------|----------|
| **Top N** | `Parameters[TopN]` | Dropdown (5/10/20/All) | 10 | Header |
| **Fund** | `Ref_Legal_Entities[Fund]` | Dropdown | All | Left |
| **Country** | `Ref_Assets[Country Name]` | Multi-select chips | All | Left-center |
| **Sector** | `Ref_Leases[Tenant activity]` | Multi-select | All | Center |
| **Risk Level** | `[Tenant Risk Level]` | Multi-select | All | Right-center |
| **Min Rent** | `[Annual Rent (€/year)]` | Range slider | €0-Max | Right |

### 8.2 Cross-Filter Behavior

| Source Visual | Target Visuals | Behavior |
|---------------|----------------|----------|
| Pareto Chart | All | Filter + Highlight |
| Sector Donut | All | Filter |
| Security Scatter | Table, Cards | Highlight |
| Geographic Bar | All | Filter |
| Dependency Cards | All | Highlight tenant |
| Risk Matrix | All | Bidirectional |

---

## 9. DAX Measures

### 9.1 Core Concentration Measures

```dax
// ============================================================
// Top 1 Tenant Percentage
// Purpose: Exposure to the largest single tenant
// Threshold: Warning at 10%, Critical at 15%
// ============================================================
Top 1 Tenant % =
VAR _TotalRent = [Annual Rent (€/year)]
VAR _TenantRents =
    ADDCOLUMNS(
        SUMMARIZE(
            FILTER(
                ALL(Ref_Leases),
                [Is_Selected_lease_measure] = 1 &&
                Ref_Leases[Lease Name] <> "VACANCY"
            ),
            Ref_Leases[Lease Name]
        ),
        "@TenantRent", [Annual Rent (€/year)]
    )
VAR _Top1Rent = MAXX(_TenantRents, [@TenantRent])
RETURN
DIVIDE(_Top1Rent, _TotalRent, 0)

// ============================================================
// Top 5 Tenants Percentage
// Purpose: Cumulative exposure to 5 largest tenants
// Threshold: Warning at 30%, Critical at 40%
// ============================================================
Top 5 Tenants % =
VAR _TotalRent = [Annual Rent (€/year)]
VAR _TenantRents =
    ADDCOLUMNS(
        SUMMARIZE(
            FILTER(
                ALL(Ref_Leases),
                [Is_Selected_lease_measure] = 1 &&
                Ref_Leases[Lease Name] <> "VACANCY"
            ),
            Ref_Leases[Lease Name]
        ),
        "@TenantRent", [Annual Rent (€/year)]
    )
VAR _RankedTenants =
    ADDCOLUMNS(
        _TenantRents,
        "@Rank", RANKX(_TenantRents, [@TenantRent], , DESC, DENSE)
    )
VAR _Top5Rent =
    SUMX(
        FILTER(_RankedTenants, [@Rank] <= 5),
        [@TenantRent]
    )
RETURN
DIVIDE(_Top5Rent, _TotalRent, 0)

// ============================================================
// Top 10 Tenants Percentage
// Purpose: Cumulative exposure to 10 largest tenants
// Threshold: Warning at 50%, Critical at 60%
// ============================================================
Top 10 Tenants % =
VAR _TotalRent = [Annual Rent (€/year)]
VAR _TenantRents =
    ADDCOLUMNS(
        SUMMARIZE(
            FILTER(
                ALL(Ref_Leases),
                [Is_Selected_lease_measure] = 1 &&
                Ref_Leases[Lease Name] <> "VACANCY"
            ),
            Ref_Leases[Lease Name]
        ),
        "@TenantRent", [Annual Rent (€/year)]
    )
VAR _RankedTenants =
    ADDCOLUMNS(
        _TenantRents,
        "@Rank", RANKX(_TenantRents, [@TenantRent], , DESC, DENSE)
    )
VAR _Top10Rent =
    SUMX(
        FILTER(_RankedTenants, [@Rank] <= 10),
        [@TenantRent]
    )
RETURN
DIVIDE(_Top10Rent, _TotalRent, 0)

// ============================================================
// Top N Tenants Percentage (Dynamic via Parameter)
// Purpose: Flexible concentration calculation
// Usage: With TopN parameter slicer
// ============================================================
Top N Tenants % =
VAR _N = SELECTEDVALUE('Parameters'[TopN], 5)
VAR _TotalRent = [Annual Rent (€/year)]
VAR _TenantRents =
    ADDCOLUMNS(
        SUMMARIZE(
            FILTER(
                ALL(Ref_Leases),
                [Is_Selected_lease_measure] = 1 &&
                Ref_Leases[Lease Name] <> "VACANCY"
            ),
            Ref_Leases[Lease Name]
        ),
        "@TenantRent", [Annual Rent (€/year)]
    )
VAR _RankedTenants =
    ADDCOLUMNS(
        _TenantRents,
        "@Rank", RANKX(_TenantRents, [@TenantRent], , DESC, DENSE)
    )
VAR _TopNRent =
    SUMX(
        FILTER(_RankedTenants, [@Rank] <= _N),
        [@TenantRent]
    )
RETURN
DIVIDE(_TopNRent, _TotalRent, 0)
```

### 9.2 HHI & Diversification Measures

```dax
// ============================================================
// HHI Concentration Index
// Purpose: Herfindahl-Hirschman Index for market concentration
// Formula: Sum of squared market shares (x 10,000)
// Interpretation:
//   < 1500  = Unconcentrated / Diversified
//   1500-2500 = Moderately Concentrated
//   > 2500  = Highly Concentrated
// ============================================================
HHI Concentration =
VAR _TotalRent = [Annual Rent (€/year)]
VAR _TenantRents =
    ADDCOLUMNS(
        SUMMARIZE(
            FILTER(
                ALL(Ref_Leases),
                [Is_Selected_lease_measure] = 1 &&
                Ref_Leases[Lease Name] <> "VACANCY"
            ),
            Ref_Leases[Lease Name]
        ),
        "@TenantRent", [Annual Rent (€/year)]
    )
RETURN
SUMX(
    _TenantRents,
    POWER(DIVIDE([@TenantRent], _TotalRent, 0) * 100, 2)
)

// ============================================================
// Count Distinct Tenants
// Purpose: Number of unique tenants (excluding vacancy)
// ============================================================
Count Distinct Tenants =
CALCULATE(
    DISTINCTCOUNT(Ref_Leases[Lease Name]),
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] <> "VACANCY"
    )
)

// ============================================================
// Sector Diversification Index
// Purpose: HHI applied to industry sectors
// Lower = More diversified across sectors
// ============================================================
Sector HHI =
VAR _TotalRent = [Annual Rent (€/year)]
VAR _SectorRents =
    ADDCOLUMNS(
        SUMMARIZE(
            FILTER(
                ALL(Ref_Leases),
                [Is_Selected_lease_measure] = 1 &&
                Ref_Leases[Lease Name] <> "VACANCY"
            ),
            Ref_Leases[Tenant activity]
        ),
        "@SectorRent", [Annual Rent (€/year)]
    )
RETURN
SUMX(
    _SectorRents,
    POWER(DIVIDE([@SectorRent], _TotalRent, 0) * 100, 2)
)

// ============================================================
// Count Distinct Sectors
// Purpose: Number of unique tenant sectors
// ============================================================
Count Distinct Sectors =
CALCULATE(
    DISTINCTCOUNT(Ref_Leases[Tenant activity]),
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] <> "VACANCY" &&
        NOT ISBLANK(Ref_Leases[Tenant activity])
    )
)
```

### 9.3 Tenant-Level Measures

```dax
// ============================================================
// Tenant Rent Rank
// Purpose: Ranking by annual rent contribution
// ============================================================
Tenant Rent Rank =
VAR _CurrentTenantRent = [Annual Rent (€/year)]
VAR _TenantRents =
    ADDCOLUMNS(
        SUMMARIZE(
            FILTER(
                ALL(Ref_Leases),
                [Is_Selected_lease_measure] = 1 &&
                Ref_Leases[Lease Name] <> "VACANCY"
            ),
            Ref_Leases[Lease Name]
        ),
        "@TenantRent", [Annual Rent (€/year)]
    )
RETURN
RANKX(_TenantRents, [@TenantRent], , DESC, DENSE)

// ============================================================
// Tenant % of Portfolio
// Purpose: Individual tenant's share of total rent
// ============================================================
Tenant % of Portfolio =
VAR _TenantRent = [Annual Rent (€/year)]
VAR _TotalRent =
    CALCULATE(
        [Annual Rent (€/year)],
        ALL(Ref_Leases[Lease Name])
    )
RETURN
DIVIDE(_TenantRent, _TotalRent, 0)

// ============================================================
// Tenant Cumulative %
// Purpose: Running cumulative % for Pareto analysis
// ============================================================
Tenant Cumulative % =
VAR _CurrentTenant = SELECTEDVALUE(Ref_Leases[Lease Name])
VAR _CurrentRank = [Tenant Rent Rank]
VAR _TenantRents =
    ADDCOLUMNS(
        SUMMARIZE(
            FILTER(
                ALL(Ref_Leases),
                [Is_Selected_lease_measure] = 1 &&
                Ref_Leases[Lease Name] <> "VACANCY"
            ),
            Ref_Leases[Lease Name]
        ),
        "@TenantRent", [Annual Rent (€/year)]
    )
VAR _RankedTenants =
    ADDCOLUMNS(
        _TenantRents,
        "@Rank", RANKX(_TenantRents, [@TenantRent], , DESC, DENSE)
    )
VAR _CumulativeRent =
    SUMX(
        FILTER(_RankedTenants, [@Rank] <= _CurrentRank),
        [@TenantRent]
    )
VAR _TotalRent = SUMX(_TenantRents, [@TenantRent])
RETURN
DIVIDE(_CumulativeRent, _TotalRent, 0)

// ============================================================
// Tenant Asset Count
// Purpose: Number of distinct assets tenant occupies
// ============================================================
Tenant Asset Count =
CALCULATE(
    DISTINCTCOUNT(Ref_Assets[Asset Code]),
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1
    )
)

// ============================================================
// Tenant Unit Count
// Purpose: Number of units tenant occupies
// ============================================================
Tenant Unit Count =
CALCULATE(
    DISTINCTCOUNT(Ref_Units[Prop_Unit_Code]),
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1
    )
)

// ============================================================
// Is Single Asset Tenant
// Purpose: Flag tenants with concentration in one asset
// ============================================================
Is Single Asset Tenant =
IF([Tenant Asset Count] = 1, TRUE(), FALSE())
```

### 9.4 Security & Risk Measures

```dax
// ============================================================
// Tenant Total Security (€)
// Purpose: Sum of deposit and bank guarantee for tenant
// ============================================================
Tenant Total Security (€) =
[Deposit amount (€)] + [Bank guarantee (€)]

// ============================================================
// Tenant Security Coverage (months)
// Purpose: Months of rent covered by security
// Target: 6+ months for low risk
// ============================================================
Tenant Security Coverage =
VAR _TotalSecurity = [Tenant Total Security (€)]
VAR _MonthlyRent = [Rent (€/month)]
RETURN
DIVIDE(_TotalSecurity, _MonthlyRent, 0)

// ============================================================
// Avg Security Coverage
// Purpose: Portfolio average security coverage
// ============================================================
Avg Security Coverage =
VAR _TenantCoverage =
    ADDCOLUMNS(
        SUMMARIZE(
            FILTER(
                ALL(Ref_Leases),
                [Is_Selected_lease_measure] = 1 &&
                Ref_Leases[Lease Name] <> "VACANCY"
            ),
            Ref_Leases[Lease Name]
        ),
        "@Coverage", [Tenant Security Coverage]
    )
RETURN
AVERAGEX(_TenantCoverage, [@Coverage])

// ============================================================
// Tenant WALT (years)
// Purpose: Weighted average lease term for tenant
// ============================================================
Tenant WALT (years) =
VAR _TenantLeases =
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1
    )
VAR _WeightedTerm =
    SUMX(
        _TenantLeases,
        [Remaining Lease Term (years)] * [Annual Rent (€/year)]
    )
VAR _TotalRent =
    SUMX(_TenantLeases, [Annual Rent (€/year)])
RETURN
DIVIDE(_WeightedTerm, _TotalRent, 0)

// ============================================================
// Tenant Next Expiry
// Purpose: Earliest expiry date for tenant's leases
// ============================================================
Tenant Next Expiry =
MINX(
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        NOT ISBLANK(Ref_Leases[Lease_End_Date])
    ),
    Ref_Leases[Lease_End_Date]
)

// ============================================================
// Tenant Risk Level
// Purpose: Composite risk assessment
// Logic: Based on concentration, asset dependency, security, WALT
// ============================================================
Tenant Risk Level =
VAR _Concentration = [Tenant % of Portfolio]
VAR _IsSingleAsset = [Is Single Asset Tenant]
VAR _SecurityCoverage = [Tenant Security Coverage]
VAR _WALT = [Tenant WALT (years)]
RETURN
SWITCH(
    TRUE(),
    // High Risk conditions
    _Concentration >= 0.10 && _IsSingleAsset, "High",
    _Concentration >= 0.15, "High",
    _SecurityCoverage < 2, "High",
    // Medium Risk conditions
    _Concentration >= 0.05 && _IsSingleAsset, "Medium",
    _Concentration >= 0.10, "Medium",
    _SecurityCoverage < 4, "Medium",
    _WALT < 2, "Medium",
    // Low Risk (default)
    "Low"
)

// ============================================================
// Tenant Risk Score (Numeric)
// Purpose: Numeric score for sorting and analysis (1-10 scale)
// ============================================================
Tenant Risk Score =
VAR _Concentration = [Tenant % of Portfolio]
VAR _IsSingleAsset = [Is Single Asset Tenant]
VAR _SecurityCoverage = [Tenant Security Coverage]
VAR _WALT = [Tenant WALT (years)]
VAR _BaseScore = 5  // Neutral starting point
VAR _ConcentrationPenalty =
    SWITCH(
        TRUE(),
        _Concentration >= 0.15, 3,
        _Concentration >= 0.10, 2,
        _Concentration >= 0.05, 1,
        0
    )
VAR _SingleAssetPenalty = IF(_IsSingleAsset && _Concentration >= 0.05, 2, 0)
VAR _SecurityBonus =
    SWITCH(
        TRUE(),
        _SecurityCoverage >= 6, -2,
        _SecurityCoverage >= 3, -1,
        _SecurityCoverage < 2, 2,
        0
    )
VAR _WALTBonus =
    SWITCH(
        TRUE(),
        _WALT >= 5, -1,
        _WALT < 2, 1,
        0
    )
RETURN
MIN(10, MAX(1, _BaseScore + _ConcentrationPenalty + _SingleAssetPenalty + _SecurityBonus + _WALTBonus))
```

### 9.5 Narrative & Status Measures

```dax
// ============================================================
// Concentration Status Narrative
// Purpose: Generate summary text for data storytelling
// ============================================================
Concentration Status Narrative =
VAR _Top1 = [Top 1 Tenant %]
VAR _Top10 = [Top 10 Tenants %]
VAR _HHI = [HHI Concentration]
VAR _TenantCount = [Count Distinct Tenants]
VAR _SingleAssetCount =
    COUNTROWS(
        FILTER(
            SUMMARIZE(
                FILTER(ALL(Ref_Leases), [Is_Selected_lease_measure] = 1 && Ref_Leases[Lease Name] <> "VACANCY"),
                Ref_Leases[Lease Name]
            ),
            [Tenant Asset Count] = 1 && [Tenant % of Portfolio] >= 0.05
        )
    )
VAR _Status =
    SWITCH(
        TRUE(),
        _HHI >= 2500, "CONCENTRATED",
        _HHI >= 1500, "MODERATE",
        "DIVERSIFIED"
    )
RETURN
SWITCH(
    _Status,
    "CONCENTRATED",
        "⚠ HIGH CONCENTRATION: Top tenant at " & FORMAT(_Top1, "0.0%") &
        " and Top 10 at " & FORMAT(_Top10, "0.0%") &
        ". HHI of " & FORMAT(_HHI, "#,##0") & " indicates elevated risk. " &
        FORMAT(_SingleAssetCount, "#,##0") & " tenant(s) with single-asset dependency require monitoring.",
    "MODERATE",
        "⚡ MODERATE CONCENTRATION: Top 10 tenants represent " & FORMAT(_Top10, "0.0%") &
        " of income. HHI at " & FORMAT(_HHI, "#,##0") & " is within acceptable range. " &
        FORMAT(_TenantCount, "#,##0") & " tenants provide reasonable diversification.",
    "DIVERSIFIED",
        "✓ WELL DIVERSIFIED: " & FORMAT(_TenantCount, "#,##0") & " tenants across portfolio. " &
        "Top 10 concentration of " & FORMAT(_Top10, "0.0%") &
        " and HHI of " & FORMAT(_HHI, "#,##0") & " indicate low concentration risk."
)

// ============================================================
// Concentration Status Color
// Purpose: Return color for status indicators
// ============================================================
Concentration Status Color =
VAR _HHI = [HHI Concentration]
RETURN
SWITCH(
    TRUE(),
    _HHI >= 2500, "#DC2626",  // Crimson
    _HHI >= 1500, "#D97706",  // Amber
    "#059669"                  // Emerald
)

// ============================================================
// Top Tenant Alert
// Purpose: Alert message for largest tenant
// ============================================================
Top Tenant Alert =
VAR _Top1Pct = [Top 1 Tenant %]
VAR _Top1Name =
    MAXX(
        TOPN(
            1,
            ADDCOLUMNS(
                SUMMARIZE(
                    FILTER(ALL(Ref_Leases), [Is_Selected_lease_measure] = 1 && Ref_Leases[Lease Name] <> "VACANCY"),
                    Ref_Leases[Lease Name]
                ),
                "@Rent", [Annual Rent (€/year)]
            ),
            [@Rent], DESC
        ),
        Ref_Leases[Lease Name]
    )
RETURN
IF(
    _Top1Pct >= 0.15,
    "⚠ ALERT: " & _Top1Name & " represents " & FORMAT(_Top1Pct, "0.0%") & " of portfolio rent - exceeds 15% limit",
    IF(
        _Top1Pct >= 0.10,
        "⚡ MONITOR: " & _Top1Name & " at " & FORMAT(_Top1Pct, "0.0%") & " approaching concentration limit",
        ""
    )
)
```

---

## 10. Data Storytelling Elements

### 10.1 Smart Narrative Configuration

**Template Structure**:
```
[STATUS] The portfolio has [TENANT_COUNT] active tenants with
[HHI_LEVEL] concentration (HHI: [HHI_VALUE]). Top tenant
[TOP1_NAME] represents [TOP1%] of income. Top 10 tenants
account for [TOP10%]. [ALERT_IF_APPLICABLE]
[SECURITY_STATEMENT based on average coverage]
```

**Example Outputs**:

| Status | Narrative |
|--------|-----------|
| **Diversified** | "✓ The portfolio has 145 active tenants with low concentration (HHI: 850). Top tenant MegaCorp represents 8.2% of income. Top 10 tenants account for 42.5%. Average security coverage of 5.8 months provides adequate protection." |
| **Moderate** | "⚡ The portfolio has 68 tenants with moderate concentration (HHI: 1,850). Top tenant TechGlobal represents 12.5% of income. Top 10 tenants account for 58.2%. Note: 3 tenants have single-asset dependency. Review security for tenants below 3-month coverage." |
| **Concentrated** | "⚠ ALERT: Portfolio concentration requires attention. 42 tenants with high HHI (2,650). Top tenant MegaRetail at 18.5% exceeds 15% limit. Top 10 at 72.3%. Single-asset dependency on 5 tenants. Immediate diversification strategy recommended." |

### 10.2 Tooltip Enhancements

**Pareto Bar Tooltip**:
```
┌─────────────────────────────────────┐
│  MegaCorp (Rank #1)                 │
│  ─────────────────────────────────  │
│  Annual Rent:      €300,000        │
│  % of Portfolio:   12.5%           │
│  Cumulative %:     12.5%           │
│  ─────────────────────────────────  │
│  Sector:           Retail          │
│  Assets:           3               │
│  Units:            8               │
│  ─────────────────────────────────  │
│  Security:         €75K (3.0M)     │
│  WALT:             4.2 years       │
│  Next Expiry:      15-Jun-2028     │
│  ─────────────────────────────────  │
│  Risk Level:       ● Medium        │
└─────────────────────────────────────┘
```

**Security Scatter Bubble Tooltip**:
```
┌─────────────────────────────────────┐
│  TechInc                            │
│  ─────────────────────────────────  │
│  Annual Rent:      €250,000        │
│  Security:         €50,000         │
│  Coverage:         2.4 months      │
│  ─────────────────────────────────  │
│  Area:             1,250 sqm       │
│  Assets:           1 ⚠            │
│  ─────────────────────────────────  │
│  Risk:             HIGH            │
│  Reason:           Single asset +  │
│                    Low security    │
└─────────────────────────────────────┘
```

### 10.3 Insight Annotations

| Trigger Condition | Annotation Text | Visual Placement |
|-------------------|-----------------|------------------|
| Top 1 Tenant >15% | "⚠ Concentration breach" | KPI card banner |
| HHI >2500 | "High concentration alert" | Gauge annotation |
| Single-asset tenant >5% | "Dependency risk" | Pareto bar label |
| Security <2 months | "Under-secured" | Scatter point label |
| Top 10 >60% | "Consider diversification" | Cumulative line marker |

---

## 11. Interactivity & Drill-Through

### 11.1 Cross-Filtering Matrix

| Action | Source | Affected Visuals |
|--------|--------|------------------|
| Click Pareto bar | Top 10 Chart | All |
| Click sector segment | Donut Chart | All except Gauge |
| Click scatter bubble | Security Chart | Table highlight |
| Click country bar | Geographic Chart | All |
| Click dependency card | Alert Cards | All highlight |
| Click table row | Risk Matrix | All highlight |

### 11.2 Drill-Through Configuration

**From**: Pareto chart bar or Risk Matrix row
**To**: Tenant Detail Page (if available)

**Pass-through fields**:
- Tenant Name (Lease Name)
- Date context
- Filter context (country, sector)

**Tenant Detail Page Content**:
- All leases for tenant
- Payment history
- Security documents
- Contact information
- Lease timeline

### 11.3 Bookmark Navigation

| Bookmark | Purpose | Filters Applied |
|----------|---------|-----------------|
| All Tenants | Full portfolio view | None |
| Top 10 Focus | Concentration analysis | TopN = 10 |
| High Risk Only | Risk assessment | Risk Level = "High" |
| Single Asset | Dependency review | Assets = 1 |
| By Sector | Diversification view | Sector slicer expanded |
| Export View | Clean export layout | Minimal filters |

---

## 12. Mobile Layout

### 12.1 Phone Layout (Portrait)

```
┌────────────────────────────┐
│  CONCENTRATION & RISK      │
│  [Date] [Top N ▼]          │
├────────────────────────────┤
│  ┌──────────┬───────────┐  │
│  │  12.5%   │  56.8%    │  │
│  │ Top 1 %  │ Top 10 %  │  │
│  └──────────┴───────────┘  │
│  ┌──────────┬───────────┐  │
│  │  1,850   │   145     │  │
│  │   HHI    │  Tenants  │  │
│  └──────────┴───────────┘  │
├────────────────────────────┤
│  TOP 5 TENANTS             │
│  ┌────────────────────────┐│
│  │ 1. MegaCorp    12.5% ● ││
│  │ 2. TechInc     10.4% ● ││
│  │ 3. FoodCo       7.5% ● ││
│  │ 4. LogiTrans    6.7% ● ││
│  │ 5. ServicePro   6.0% ● ││
│  └────────────────────────┘│
├────────────────────────────┤
│  SECTOR MIX (Donut)        │
│  ┌────────────────────────┐│
│  │     ▓▓▓▓▓▓▓▓▓▓        ││
│  │   Office 35%           ││
│  │   Retail 28%           ││
│  │   Industrial 18%       ││
│  └────────────────────────┘│
├────────────────────────────┤
│  ⚠ ALERTS                  │
│  ┌────────────────────────┐│
│  │ TechInc: Single-asset  ││
│  │ RetailMax: Low security││
│  └────────────────────────┘│
└────────────────────────────┘
```

### 12.2 Tablet Layout (Landscape)

Similar to desktop but with:
- 2-column KPI layout (4 + 2)
- Pareto chart reduced height
- Stacked secondary charts (2 per row)
- Scrollable risk matrix

---

## 13. Export Configuration

### 13.1 Excel Export Template

**Worksheet 1: Executive Summary**

| Metric | Value | Threshold | Status |
|--------|-------|-----------|--------|
| Report Date | [Date] | | |
| Total Portfolio Rent | [€] | | |
| Distinct Tenants | [#] | | |
| Top 1 Tenant % | [%] | 15% | [●/○] |
| Top 5 Tenants % | [%] | 40% | [●/○] |
| Top 10 Tenants % | [%] | 60% | [●/○] |
| HHI Index | [#] | 2500 | [●/○] |
| Avg Security Coverage | [M] | 3M | [●/○] |

**Worksheet 2: Tenant Ranking**
- Full risk matrix table with all columns

**Worksheet 3: Sector Analysis**
- Sector breakdown with rent, %, tenant count

**Worksheet 4: Single-Asset Tenants**
- Filtered list of single-asset dependencies

### 13.2 PDF Export

**Page 1**: KPIs + Pareto Chart
**Page 2**: Sector + Geographic + Security Scatter
**Page 3**: Top 20 Tenant Table
**Page 4**: Single-Asset Alert Summary

---

## 14. Conditional Formatting Rules

### 14.1 Concentration Percentage Formatting

| Range | Background | Font | Icon |
|-------|------------|------|------|
| ≥ Threshold (e.g., 15% for Top 1) | #FEE2E2 | #DC2626 | ⚠ |
| Warning Zone (e.g., 10-15%) | #FEF3C7 | #D97706 | ⚡ |
| Below Threshold | None | Standard | ✓ |

### 14.2 HHI Index Formatting

| Range | Zone Color | Label |
|-------|------------|-------|
| < 1500 | Emerald #059669 | Diversified |
| 1500 - 2500 | Amber #D97706 | Moderate |
| > 2500 | Crimson #DC2626 | Concentrated |

### 14.3 Security Coverage Formatting

| Range | Background | Font |
|-------|------------|------|
| ≥ 6 months | #DCFCE7 | #059669 |
| 3 - 6 months | #FEF3C7 | #D97706 |
| < 3 months | #FEE2E2 | #DC2626 |

### 14.4 Risk Level Badge Formatting

| Level | Background | Border | Font |
|-------|------------|--------|------|
| High | #DC2626 | #991B1B | White |
| Medium | #D97706 | #B45309 | Black |
| Low | #059669 | #047857 | White |

---

## 15. Performance Considerations

### 15.1 Measure Optimization

- **Single scan patterns**: All tenant ranking measures reuse the same SUMMARIZE base
- **VAR caching**: Common calculations stored in variables
- **DISTINCTCOUNT efficiency**: Used for tenant/asset counts
- **Avoid row context**: Measures designed for filter context only

### 15.2 Visual Performance

- **TopN filtering**: Show only Top 10/20 by default
- **Paginated table**: 25 rows per page
- **Delayed tooltips**: Calculate on hover, not preload
- **Gauge simplification**: Use native gauge, not custom visual

### 15.3 Refresh Optimization

- No calculated tables for concentration metrics
- All measures compute at query time
- Filter pushdown enabled for tenant/asset filters

---

## 16. Appendix

### 16.1 Measure Dependencies

```
[Top 1 Tenant %]
├── [Annual Rent (€/year)]
└── [Is_Selected_lease_measure]

[HHI Concentration]
├── [Annual Rent (€/year)]
└── [Is_Selected_lease_measure]

[Tenant Risk Level]
├── [Tenant % of Portfolio]
│   └── [Annual Rent (€/year)]
├── [Is Single Asset Tenant]
│   └── [Tenant Asset Count]
├── [Tenant Security Coverage]
│   ├── [Deposit amount (€)]
│   ├── [Bank guarantee (€)]
│   └── [Rent (€/month)]
└── [Tenant WALT (years)]
    └── [Remaining Lease Term (years)]
```

### 16.2 Parameters Table

Create a disconnected parameter table for Top N slicer:

```dax
Parameters = DATATABLE(
    "TopN", INTEGER,
    "Label", STRING,
    {
        {5, "Top 5"},
        {10, "Top 10"},
        {20, "Top 20"},
        {999, "All"}
    }
)
```

### 16.3 Related Reports

| Report | Relationship |
|--------|--------------|
| Report 1: Overview | Sources tenant count and diversification metrics |
| Report 2: Lease Expiry | Tenant expiry dates feed next expiry column |
| Report 4: Rental Income | Rent values power concentration calculations |

### 16.4 INREV Disclosure Mapping

| INREV Metric | Report Measure | Location |
|--------------|----------------|----------|
| Tenant Diversification | [HHI Concentration] | KPI Card 6 |
| Top 10 Tenants Exposure | [Top 10 Tenants %] | KPI Card 3 |
| Largest Single Tenant | [Top 1 Tenant %] | KPI Card 1 |
| Tenant Count | [Count Distinct Tenants] | KPI Card 5 |

### 16.5 Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-01-10 | Initial | Base specification |
| 2.0 | 2026-01-15 | Enhanced | Added brand alignment, market benchmarks, risk scoring, storytelling, mobile layouts |

--

*Document generated following Real Estate Brand Style Guide v1.0, INREV Risk Guidelines, and Power BI Dashboard Design Best Practices.*
