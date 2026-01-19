# Report 1: Tenancy Schedule Overview - Enhanced Specification

> **Version 2.0 - Enhanced with Professional Visual Design & Data Storytelling**
>
> Based on market research from JLL Technologies, CBRE BI solutions, EPRA/INREV standards, and institutional real estate reporting best practices.

---

## A. Market Benchmark Analysis

### Industry Best Practices (Sources: JLL, CBRE, Stringfest Analytics)

| Best Practice | Implementation |
|---------------|----------------|
| **Executive Summary First** | 6 hero KPIs visible without scrolling (above the fold) |
| **Progressive Disclosure** | Summary → Charts → Detailed Matrix hierarchy |
| **EPRA-Compliant Metrics** | Use standardized property metrics (EPRA BPR Guidelines) |
| **Benchmark Context** | Show portfolio vs market/target comparisons |
| **Action-Oriented Alerts** | Conditional formatting with clear thresholds |
| **Multi-Currency Transparency** | Show base currency (EUR) with source currency context |
| **Date Awareness** | Prominent reference date with "as of" context |

### Competitive Analysis

| Feature | JLL BI | CBRE Dashboard | **Our Implementation** |
|---------|--------|----------------|------------------------|
| Real-time data | ✅ | ✅ | ⚠️ Refresh-dependent |
| Mobile-first | ✅ | ⚠️ | ✅ Responsive design |
| Custom branding | ⚠️ | ✅ | ✅ Real Estate theme |
| WALT/WALB emphasis | ✅ | ✅ | ✅ Hero KPIs |
| Export to Excel | ✅ | ✅ | ✅ 71-column export |
| Drill-through | ✅ | ✅ | ✅ Lease detail page |
| Vacancy tracking | ✅ | ✅ | ✅ Integrated |

---

## B. Enhanced Visual Design

### B.1 Page Layout Wireframe (16:9 - 1280×720px)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                              HEADER ZONE (64px)                                  │ │
│ │  Real Estate    TENANCY SCHEDULE OVERVIEW              As of: [15/01/2026 ▼]     │ │
│ │                Portfolio Snapshot at Selected Date                               │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                             FILTER BAR (48px)                                    │ │
│ │  [Fund ▼]  [Country ▼]  [Asset ▼]  [Asset Class ▼]  [Valuator ▼]  [Clear All]   │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                            KPI HERO ZONE (100px)                                 │ │
│ │ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐        │ │
│ │ │ €2.4M   │ │ 45,230  │ │   256   │ │   4.2   │ │   2.8   │ │  95.5%  │        │ │
│ │ │ Annual  │ │ Rentable│ │ Active  │ │  WALT   │ │  WALB   │ │ Occupan.│        │ │
│ │ │  Rent   │ │  Area   │ │ Leases  │ │ (years) │ │ (years) │ │  Rate   │        │ │
│ │ │ +5.2%▲  │ │ +2.1%▲  │ │  +12▲   │ │ ▲0.3yrs │ │ ●stable │ │ +1.5pp▲ │        │ │
│ │ └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘        │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌───────────────────────────────────────┐ ┌───────────────────────────────────────┐ │
│ │         CHART ZONE LEFT (270px)       │ │        CHART ZONE RIGHT (270px)       │ │
│ │                                       │ │                                       │ │
│ │  TOP 10 ASSETS BY ANNUAL RENT         │ │   PORTFOLIO COMPOSITION               │ │
│ │  ┌───────────────────────────────┐   │ │   ┌───────────────────────────────┐   │ │
│ │  │ Alpha      ████████████ €580K │   │ │   │     BY COUNTRY   │  BY CLASS  │   │ │
│ │  │ Beta       ██████████   €420K │   │ │   │   ┌─────────┐   │ ┌─────────┐ │   │ │
│ │  │ Gamma      █████████    €350K │   │ │   │   │   FR    │   │ │  Office │ │   │ │
│ │  │ Delta      ████████     €320K │   │ │   │   │  65%    │   │ │   58%   │ │   │ │
│ │  │ Epsilon    ███████      €280K │   │ │   │   │   DE    │   │ │  Retail │ │   │ │
│ │  │ Others     ██████████   €450K │   │ │   │   │  20%    │   │ │   32%   │ │   │ │
│ │  └───────────────────────────────┘   │ │   │   └─────────┘   │ └─────────┘ │   │ │
│ │  Total: €2.4M | Top 5: 81%           │ │   └───────────────────────────────┘   │ │
│ └───────────────────────────────────────┘ └───────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                        INSIGHT BANNER (40px) - Conditional                       │ │
│ │  💡 Portfolio WALT of 4.2 years exceeds market benchmark (3.8 yrs)              │ │
│ │  ⚠️ 3 leases (€125K annual rent) have break options within 90 days             │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                      TENANCY SCHEDULE MATRIX (200px min)                         │ │
│ │  ┌─────────┬───────────────────────────────────────────────────────────────┐   │ │
│ │  │ Expand/ │                    [Column Headers]                 [Export📥] │   │ │
│ │  │ Collapse│ Fund │ Asset │ Unit │ Tenant │ Area │ Rent │ WALT │ Break... │   │ │
│ │  ├─────────┼──────┼───────┼──────┼────────┼──────┼──────┼──────┼──────────│   │ │
│ │  │ ▼ FUND A│      │       │      │        │12.5K │€1.2M │ 4.5  │ Dec 2027 │   │ │
│ │  │   ▼ Alph│      │       │      │        │ 3.2K │€350K │ 5.1  │ Jun 2028 │   │ │
│ │  │     U101│      │       │      │ ABC Ltd│  800 │ €95K │ 5.1  │ Jun 2028 │   │ │
│ │  │     U102│      │       │      │ XYZ Co │  650 │ €78K │ 4.2  │ Mar 2026 │   │ │
│ │  └─────────┴──────┴───────┴──────┴────────┴──────┴──────┴──────┴──────────┘   │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
│                                                                                     │
│ ┌─────────────────────────────────────────────────────────────────────────────────┐ │
│ │                              FOOTER (32px)                                       │ │
│ │  Last Refresh: 15/01/2026 08:30 | Source: Yardi | Page 1 of 5 | © Real Estate     │ │
│ └─────────────────────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

### B.2 Header Zone Design

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  ┌──────┐                                                                           │
│  │ realestate │ Real Estate          TENANCY SCHEDULE OVERVIEW           As of: [15/01/2026 ▼]   │
│  └──────┘              Portfolio Snapshot at Selected Date                          │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘

Design Specifications:
- Background: Gradient from #5D6468 to #4B5358
- Logo: Left-aligned, 48px height, 24px margin
- Title: "TENANCY SCHEDULE OVERVIEW" - 24px Segoe UI Semibold, #FFFFFF
- Subtitle: "Portfolio Snapshot at Selected Date" - 14px Segoe UI Light, #E5E7EB
- Date Slicer: Right-aligned, dropdown style, white text on transparent background
- Height: 64px total
```

### B.3 Filter Bar Design

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│ [Fund ▼] All Funds    [Country ▼] All    [Asset ▼] All    [Clear All Filters]       │
└─────────────────────────────────────────────────────────────────────────────────────┘

Design Specifications:
- Background: #F5F5F5
- Border-bottom: 1px solid #E5E7EB
- Slicer Style: Dropdown, pill-shaped, 32px height
- Active Filter: Slate Gray (#5D6468) background, white text
- Default: White background, gray text, 1px gray border
- Clear Button: Text link style, right-aligned, #2563EB
- Height: 48px total
```

---

## C. KPI Card Design Specifications

### C.1 KPI Card Component

Each of the 6 hero KPIs follows this enhanced design:

```
┌───────────────────────────────────────────────────┐
│  ▲ +5.2% vs LY                           💶       │  ← Trend (12px) + Icon
│                                                   │
│              €2,400,000                           │  ← Primary Value (32px Bold)
│                                                   │
│           Annual Rent (EUR)                       │  ← Label (12px Gray)
│  ─────────────────────────────────────────────── │  ← Accent Line (semantic)
│  Target: €2,350,000 | Variance: +2.1%            │  ← Comparison (10px)
└───────────────────────────────────────────────────┘

Width: 180px
Height: 110px
Background: #FFFFFF
Border: 1px solid #E5E7EB
Border-radius: 8px
Box-shadow: 0 2px 4px rgba(0,0,0,0.05)
Padding: 16px
Accent Line: 3px height, full width, semantic color
```

### C.2 KPI Definitions and Formatting

| # | KPI | Measure | Format | Trend Source | Threshold | Accent Color |
|---|-----|---------|--------|--------------|-----------|--------------|
| 1 | **Annual Rent** | `[Annual Rent (€/year)]` | €#,##0 | YoY % | — | `#5D6468` |
| 2 | **Rentable Area** | `[Rentable area (sqm)]` | #,##0 sqm | YoY % | — | `#5D6468` |
| 3 | **Active Leases** | `[Count Active Leases]` | #,##0 | YoY Δ | — | `#5D6468` |
| 4 | **WALT** | `[Compound WALT]` | 0.0 yrs | vs Target | < 3 🔴 | Dynamic |
| 5 | **WALB** | `[Compound WALB]` | 0.0 yrs | vs Target | < 1 🔴 | Dynamic |
| 6 | **Occupancy Rate** | `[Occupancy Rate %]` | 0.0% | YoY pp | < 90% 🔴 | Dynamic |

### C.3 Conditional Formatting Rules

**WALT Card:**
```
IF [Compound WALT] >= 5 THEN
    Accent: #059669 (Green), Icon: ▲, Trend: "Strong"
ELSE IF [Compound WALT] >= 3 THEN
    Accent: #D97706 (Amber), Icon: ●, Trend: "Monitor"
ELSE
    Accent: #DC2626 (Red), Icon: ▼, Trend: "At Risk"
```

**WALB Card:**
```
IF [Compound WALB] >= 2 THEN
    Accent: #059669 (Green), Icon: ▲
ELSE IF [Compound WALB] >= 1 THEN
    Accent: #D97706 (Amber), Icon: ●
ELSE
    Accent: #DC2626 (Red), Icon: ▼
```

**Occupancy Rate Card:**
```
IF [Occupancy Rate %] >= 0.95 THEN
    Accent: #059669 (Green), Icon: ▲
ELSE IF [Occupancy Rate %] >= 0.85 THEN
    Accent: #D97706 (Amber), Icon: ●
ELSE
    Accent: #DC2626 (Red), Icon: ▼
```

---

## D. Chart Specifications

### D.1 Top 10 Assets by Annual Rent (Primary Chart)

**Visual Type**: Clustered Bar Chart (Horizontal)

**Configuration**:
```yaml
Axis: Ref_Assets[Asset Name]
Values: [Annual Rent (€/year)]
Sort: Descending by Value
Top N Filter: 10 (with "Others" aggregation)

Styling:
  Bar Color: #5D6468 (primary series)
  Bar Corner Radius: 4px
  Data Labels: Outside end, €#,##0
  Category Labels: 12px Segoe UI, #1A1A1A
  Gridlines: Dotted, #E5E7EB

Annotations:
  - Reference line at portfolio average
  - "Top 5 = X%" subtitle
```

**DAX for Others Aggregation**:
```dax
// ============================================================
// Top 10 Assets with Others
// Purpose: Show top 10 assets + aggregated "Others"
// ============================================================
Annual Rent Top 10 Assets =
VAR Top10 =
    TOPN(10, ALL(Ref_Assets[Asset Name]), [Annual Rent (€/year)], DESC)
VAR CurrentAsset = SELECTEDVALUE(Ref_Assets[Asset Name])
RETURN
IF(
    CurrentAsset IN Top10,
    [Annual Rent (€/year)],
    BLANK()
)

Others Annual Rent =
VAR Top10 =
    TOPN(10, ALL(Ref_Assets[Asset Name]), [Annual Rent (€/year)], DESC)
RETURN
CALCULATE(
    [Annual Rent (€/year)],
    NOT(Ref_Assets[Asset Name] IN Top10)
)
```

### D.2 Portfolio Composition (Dual Donut)

**Visual Type**: Two Donut Charts side by side

**Left Donut - By Country**:
```yaml
Values: [Annual Rent (€/year)]
Legend: Ref_Assets[Country Name]
Inner Radius: 60%
Colors:
  - France: #5D6468
  - Germany: #1E3A5F
  - Luxembourg: #059669
  - Spain: #D97706
  - Other: #9CA3AF
Data Labels: Percentage + Value
```

**Right Donut - By Asset Class**:
```yaml
Values: [Annual Rent (€/year)]
Legend: Ref_Assets[Asset Class Category]
Inner Radius: 60%
Colors:
  - Office: #5D6468
  - Retail: #1E3A5F
  - Hotel: #059669
  - Other: #9CA3AF
Data Labels: Percentage + Value
```

### D.3 Insight Banner (Conditional Smart Narrative)

**Implementation**: Multi-row card or custom visual with DAX-driven text

**Insight Categories**:

1. **Portfolio Health** (Always show):
```dax
Portfolio Health Insight =
VAR _WALT = [Compound WALT]
VAR _Benchmark = 3.8  // Market average
RETURN
IF(
    _WALT >= _Benchmark,
    "💡 Portfolio WALT of " & FORMAT(_WALT, "0.0") & " years exceeds market benchmark (" & FORMAT(_Benchmark, "0.0") & " yrs)",
    "⚠️ Portfolio WALT of " & FORMAT(_WALT, "0.0") & " years is below market benchmark (" & FORMAT(_Benchmark, "0.0") & " yrs)"
)
```

2. **Urgent Actions** (Show if conditions met):
```dax
Urgent Action Insight =
VAR _BreakLeases = [Leases with Break in 90 Days]
VAR _BreakRent = [Rent with Break in 90 Days]
RETURN
IF(
    _BreakLeases > 0,
    "⚠️ " & _BreakLeases & " leases (€" & FORMAT(_BreakRent/1000, "#,##0") & "K annual rent) have break options within 90 days",
    BLANK()
)
```

3. **Opportunity Alerts** (Show if conditions met):
```dax
Opportunity Insight =
VAR _HighOccupancy = [Occupancy Rate %] > 0.97
RETURN
IF(
    _HighOccupancy,
    "📈 High occupancy (" & FORMAT([Occupancy Rate %], "0.0%") & ") - consider rent review opportunities",
    BLANK()
)
```

---

## E. Tenancy Schedule Matrix (Enhanced)

### E.1 Matrix Configuration

**Visual Type**: Matrix with Row Hierarchy + Column Grouping

**Row Hierarchy**:
```
Level 1: Ref_Legal_Entities[Fund]
Level 2: Ref_Assets[Asset Name]
Level 3: Ref_Units[Prop_Unit_Code]
Level 4: Ref_Leases[Lease Name] (Tenant)
```

**Column Groups** (using `Ref_Calculations[Category]` for dispatcher):

| Group | Columns | Measures (Index) |
|-------|---------|------------------|
| **Asset Info** | 8 | Fund, Legal Entity, Asset Code, Name, Address, Country, Class, SubClass |
| **Unit Info** | 6 | Unit Code, Floor, Rental Type, Rentable Area, Built Area, Parking |
| **Lease Info** | 7 | Lease Code, Tenant, Type, Nature, Activity, Start, End |
| **Rent & Charges** | 8 | Annual Rent, Service Charges, Gross Rent, Rent PSM, Monthly Rent, Frequency |
| **Indexation** | 8 | CPI Index, Method, Last Index, Last Date, Next Date, Rent Before, Increase |
| **Options** | 8 | Break Date, Remaining Break, Remaining End, Type, Initiator, Renewal, Notice |
| **Securities** | 4 | Deposit, Bank Guarantee, Expiration, Bank |
| **Free Rent** | 27 | From/To/Amount for ranks 1-9 |

### E.2 Matrix Styling

**Header Row**:
```css
background-color: #5D6468;
color: #FFFFFF;
font: 12px Segoe UI Semibold;
height: 36px;
text-align: center;
border-bottom: 2px solid #4B5358;
```

**Data Rows**:
```css
/* Alternating rows */
.row-odd { background-color: #FFFFFF; }
.row-even { background-color: #F5F5F5; }

/* Hierarchy indentation */
.level-1 { padding-left: 8px; font-weight: 600; background: #E5E7EB; }
.level-2 { padding-left: 24px; font-weight: 600; }
.level-3 { padding-left: 40px; }
.level-4 { padding-left: 56px; }

font: 11px Segoe UI;
color: #1A1A1A;
height: 28px;
```

**Subtotals/Totals**:
```css
.subtotal {
    background-color: #E5E7EB;
    font-weight: 600;
    border-top: 1px solid #9CA3AF;
}
.grand-total {
    background-color: #5D6468;
    color: #FFFFFF;
    font-weight: 700;
    border-top: 2px solid #1A1A1A;
}
```

### E.3 Conditional Formatting in Matrix

| Column | Rule | Format |
|--------|------|--------|
| **WALT** | < 3 years | Background: `#FEE2E2`, Font: `#DC2626` |
| **WALB** | < 1 year | Background: `#FEE2E2`, Font: `#DC2626` |
| **Break Date** | < 6 months from today | Background: `#FEF3C7`, Font: `#D97706` |
| **Break Date** | < 3 months from today | Background: `#FEE2E2`, Font: `#DC2626` |
| **Lease End** | Expired | Background: `#FEE2E2`, Font: `#DC2626`, Strikethrough |
| **Tenant** | = "VACANCY" | Background: `#F5F5F5`, Font: `#9CA3AF`, Italic |
| **Rent PSM** | > 20% above asset avg | Background: `#DCFCE7`, Font: `#059669` |
| **Rent PSM** | > 20% below asset avg | Background: `#FEF3C7`, Font: `#D97706` |

---

## F. Data Storytelling Elements

### F.1 Narrative Framework

**Story Arc**: Status → Context → Implications → Action

1. **Status** (KPI Cards): "Where are we now?"
   - Total portfolio value, size, duration metrics

2. **Context** (Charts): "How did we get here? What's the composition?"
   - Asset breakdown, geographic mix, class distribution

3. **Implications** (Insights): "What does this mean?"
   - Smart narratives comparing to benchmarks and thresholds

4. **Action** (Alerts): "What should we do?"
   - Expiring leases, break options, vacancy concerns

### F.2 Reading Path Design

```
    ┌──────────────────────────────────────────────────────────────┐
    │                                                              │
    │  1. DATE CONTEXT ───────────────────────────────────────────►│
    │     "As of 15/01/2026"                                       │
    │                                                              │
    │  2. HEADLINE METRICS ───────────────────────────────────────►│
    │     6 KPIs scan left to right                                │
    │     Rent → Area → Leases → WALT → WALB → Occupancy          │
    │                                                              │
    │  3. COMPOSITION ANALYSIS                                     │
    │     Top 10 Assets        │    Country & Class Mix            │
    │     (Concentration)      │    (Diversification)              │
    │            │             │            │                      │
    │            ▼             │            ▼                      │
    │                                                              │
    │  4. KEY INSIGHTS ───────────────────────────────────────────►│
    │     Dynamic narrative based on current data                  │
    │                                                              │
    │  5. DETAILED INVESTIGATION                                   │
    │     Drill into matrix for lease-level details                │
    │                                                              │
    └──────────────────────────────────────────────────────────────┘
```

### F.3 Tooltip Enhancements

**Asset Tooltip (on bar chart hover)**:
```
┌────────────────────────────────────────┐
│ ASSET: Paris La Défense Tower          │
├────────────────────────────────────────┤
│ Annual Rent:      €580,000             │
│ % of Portfolio:   24.2%                │
│ Rentable Area:    1,965 sqm            │
│ Rent PSM:         €295/sqm/year        │
│ WALT:             5.1 years            │
│ Occupancy:        100%                 │
├────────────────────────────────────────┤
│ 🏢 Office | France | Fund Alpha        │
└────────────────────────────────────────┘
```

**Tenant Tooltip (on matrix row hover)**:
```
┌────────────────────────────────────────┐
│ TENANT: ABC Corporation SARL           │
├────────────────────────────────────────┤
│ Lease Code:       FR-2020-0145         │
│ Start Date:       01/03/2020           │
│ End Date:         28/02/2029           │
│ Lease Term:       9 years (3+3+3)      │
│                                        │
│ Annual Rent:      €125,000             │
│ Service Charges:  €18,500              │
│ Deposit:          €31,250 (3 months)   │
│                                        │
│ Next Break:       28/02/2026 (45 days) │
│ Status:           ⚠️ Break approaching │
└────────────────────────────────────────┘
```

### F.4 Empty State / No Data Handling

When filters result in no data:

```
┌────────────────────────────────────────────────────────────────┐
│                                                                │
│                          📊                                    │
│                                                                │
│              No leases match your selection                    │
│                                                                │
│    Try adjusting your filters or selecting a different date   │
│                                                                │
│              [Clear All Filters]                               │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

---

## G. Enhanced DAX Measures

### G.1 New Core Measures

```dax
// ============================================================
// Count Active Leases (Enhanced)
// Purpose: Count unique active leases at selected date
// Dependencies: Is_Selected_lease_measure, _ctx_Date
// ============================================================
Count Active Leases =
VAR _Date = [_ctx_Date]
RETURN
CALCULATE(
    DISTINCTCOUNT(Ref_Leases[Lease Code]),
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1 &&
        Ref_Leases[Lease Name] <> "VACANCY"
    )
)

// ============================================================
// Vacancy Rate % (Enhanced)
// Purpose: Calculate percentage of vacant area vs total area
// Uses defined vacancy records from ETL
// ============================================================
Vacancy Rate % =
VAR _TotalArea = [Rentable area (sqm)]
VAR _VacantArea =
    CALCULATE(
        [Rentable area (sqm)],
        FILTER(
            ALL(Ref_Leases),
            [Is_Selected_lease_measure] = 1 &&
            Ref_Leases[Lease Name] = "VACANCY"
        )
    )
RETURN
DIVIDE(_VacantArea, _TotalArea, 0)

// ============================================================
// Occupancy Rate % (Enhanced)
// Purpose: Inverse of vacancy rate
// ============================================================
Occupancy Rate % =
1 - [Vacancy Rate %]

// ============================================================
// Count Active Units
// Purpose: Count distinct units with active leases
// ============================================================
Count Active Units =
CALCULATE(
    DISTINCTCOUNT(Ref_Units[Prop_Unit_Code]),
    FILTER(
        ALL(Ref_Leases),
        [Is_Selected_lease_measure] = 1
    )
)
```

### G.2 Trend and Comparison Measures

```dax
// ============================================================
// Annual Rent YoY %
// Purpose: Year-over-Year change in annual rent
// ============================================================
Annual Rent YoY % =
VAR _CurrentRent = [Annual Rent (€/year)]
VAR _PriorDate = EDATE([_ctx_Date], -12)
VAR _PriorRent =
    CALCULATE(
        [Annual Rent (€/year)],
        REMOVEFILTERS(Fact_Calendar),
        Fact_Calendar[Date] = _PriorDate
    )
RETURN
DIVIDE(_CurrentRent - _PriorRent, _PriorRent, BLANK())

// ============================================================
// WALT vs Target Variance
// Purpose: Compare portfolio WALT to target threshold
// ============================================================
WALT vs Target =
VAR _Actual = [Compound WALT]
VAR _Target = 4.0  // Configurable target
RETURN
_Actual - _Target

// ============================================================
// Top 5 Rent Concentration %
// Purpose: Percentage of rent from top 5 assets
// ============================================================
Top 5 Rent Concentration % =
VAR _TotalRent = CALCULATE([Annual Rent (€/year)], ALL(Ref_Assets))
VAR _Top5Assets =
    TOPN(5, ALL(Ref_Assets[Asset Name]), [Annual Rent (€/year)], DESC)
VAR _Top5Rent =
    CALCULATE(
        [Annual Rent (€/year)],
        FILTER(ALL(Ref_Assets), Ref_Assets[Asset Name] IN _Top5Assets)
    )
RETURN
DIVIDE(_Top5Rent, _TotalRent, 0)
```

### G.3 Smart Narrative Measures

```dax
// ============================================================
// Portfolio Health Narrative
// Purpose: Generate dynamic insight text for banner
// ============================================================
Portfolio Health Narrative =
VAR _WALT = [Compound WALT]
VAR _WALB = [Compound WALB]
VAR _Occupancy = [Occupancy Rate %]
VAR _Benchmark_WALT = 3.8
VAR _Benchmark_Occupancy = 0.92

VAR _WALTStatus =
    IF(_WALT >= _Benchmark_WALT,
        "💡 Portfolio WALT of " & FORMAT(_WALT, "0.0") & " years exceeds market benchmark (" & FORMAT(_Benchmark_WALT, "0.0") & " yrs). ",
        "⚠️ Portfolio WALT of " & FORMAT(_WALT, "0.0") & " years is below market benchmark (" & FORMAT(_Benchmark_WALT, "0.0") & " yrs). "
    )

VAR _OccupancyStatus =
    IF(_Occupancy >= _Benchmark_Occupancy,
        "Occupancy is strong at " & FORMAT(_Occupancy, "0.0%") & ".",
        "Occupancy at " & FORMAT(_Occupancy, "0.0%") & " requires attention."
    )

RETURN
_WALTStatus & _OccupancyStatus

// ============================================================
// Urgent Actions Narrative
// Purpose: Generate action items for expiring leases
// ============================================================
Urgent Actions Narrative =
VAR _Date = [_ctx_Date]
VAR _90Days = _Date + 90
VAR _BreakLeases =
    CALCULATE(
        DISTINCTCOUNT(Ref_Leases[Lease Code]),
        FILTER(
            ALL(Ref_Leases),
            [Is_Selected_lease_measure] = 1 &&
            Ref_Leases[Next Break Option Date] <= _90Days &&
            Ref_Leases[Next Break Option Date] >= _Date
        )
    )
VAR _BreakRent =
    CALCULATE(
        [Annual Rent (€/year)],
        FILTER(
            ALL(Ref_Leases),
            [Is_Selected_lease_measure] = 1 &&
            Ref_Leases[Next Break Option Date] <= _90Days &&
            Ref_Leases[Next Break Option Date] >= _Date
        )
    )
RETURN
IF(
    _BreakLeases > 0,
    "⚠️ " & _BreakLeases & " lease(s) with €" & FORMAT(_BreakRent/1000, "#,##0") & "K annual rent have break options within 90 days",
    ""
)
```

### G.4 KPI Trend Indicators

```dax
// ============================================================
// WALT Trend Icon
// Purpose: Return trend icon based on WALT change
// ============================================================
WALT Trend Icon =
VAR _WALTChange = [WALT vs Target]
RETURN
SWITCH(
    TRUE(),
    _WALTChange > 0.5, "▲",
    _WALTChange >= 0, "●",
    "▼"
)

// ============================================================
// WALT Trend Color
// Purpose: Return hex color for conditional formatting
// ============================================================
WALT Trend Color =
VAR _WALT = [Compound WALT]
RETURN
SWITCH(
    TRUE(),
    _WALT >= 5, "#059669",
    _WALT >= 3, "#D97706",
    "#DC2626"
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
│ │ €2.4M   │ │ 45,230  │ │  80px
│ │  Rent   │ │  sqm    │ │
│ └─────────┘ └─────────┘ │
│ ┌─────────┐ ┌─────────┐ │
│ │   256   │ │   4.2   │ │  80px
│ │ Leases  │ │  WALT   │ │
│ └─────────┘ └─────────┘ │
│ ┌─────────┐ ┌─────────┐ │
│ │   2.8   │ │  95.5%  │ │  80px
│ │  WALB   │ │ Occupan.│ │
│ └─────────┘ └─────────┘ │
├─────────────────────────┤
│ 📊 Top 10 Assets        │
│ ┌───────────────────┐   │  180px
│ │ Alpha    ████ €580│   │
│ │ Beta     ███  €420│   │
│ │ Gamma    ██   €350│   │
│ │ [See More...]     │   │
│ └───────────────────┘   │
├─────────────────────────┤
│ 🌍 By Country           │
│ ┌───────────────────┐   │  120px
│ │    [Donut]        │   │
│ │ FR 65% | DE 20%   │   │
│ └───────────────────┘   │
├─────────────────────────┤
│ ⚠️ 3 leases expire     │  40px
│ within 90 days          │
├─────────────────────────┤
│ 📋 Lease List           │
│ ┌───────────────────┐   │
│ │ Alpha > ABC Corp  │   │  Scroll
│ │ €95K | 5.1 yrs    │   │
│ ├───────────────────┤   │
│ │ Beta > XYZ Ltd    │   │
│ │ €78K | 4.2 yrs    │   │
│ └───────────────────┘   │
├─────────────────────────┤
│ [🔍Filter] [📥Export]  │  48px
└─────────────────────────┘
```

### H.2 Mobile-Specific Features

- **Collapsible sections**: Tap to expand charts
- **Floating action button**: Filter and Export
- **Horizontal swipe**: Navigate between metric groups
- **Pull-to-refresh**: Trigger data refresh
- **Simplified matrix**: Show only key columns (Tenant, Rent, WALT, Break)

---

## I. Export Configuration

### I.1 Excel Export (Full État Locatif)

**File Naming**: `Tenancy_Schedule_{Fund}_{YYYYMMDD}.xlsx`

**Sheet Structure**:
1. **Summary** - KPI values and filter context
2. **Tenancy Schedule** - Full 71-column matrix
3. **Charts Data** - Source data for visualizations
4. **Metadata** - Report parameters and refresh time

**Column Groups in Export**:

| Group | Columns | Format Notes |
|-------|---------|--------------|
| Asset Info | A-H | Text, no formatting |
| Unit Info | I-N | Numbers: #,##0 |
| Lease Info | O-V | Dates: DD/MM/YYYY |
| Rent & Charges | W-AD | Currency: €#,##0.00 |
| Indexation | AE-AL | Mixed formats |
| Options | AM-AT | Dates + Numbers |
| Securities | AU-AX | Currency: €#,##0.00 |
| Free Rent | AY-BS | Dates + Currency |

### I.2 PDF Export

**Page Setup**:
- Orientation: Landscape
- Size: A3 (for matrix readability)
- Margins: 15mm all sides

**Content Order**:
1. Cover page with logo, title, date, filter summary
2. KPI summary (one page)
3. Charts (one page)
4. Matrix (as many pages as needed)
5. Glossary/Legend

### I.3 PowerPoint Export

**Slide Structure**:
1. Title slide with branding
2. Executive summary (KPIs)
3. Top 10 Assets chart
4. Portfolio composition charts
5. Key insights
6. Appendix: Detailed matrix (link to Excel)

---

## J. Theme JSON (Report 1 Specific)

See `TENANCY_SCHEDULE_THEME.json` in the same directory for the complete Power BI theme file that implements all specifications above.

---

## K. Implementation Checklist

### Pre-Development
- [ ] Import `TENANCY_SCHEDULE_THEME.json` to Power BI Desktop
- [ ] Verify all source measures exist in model
- [ ] Create parameter table for Top N filtering

### KPI Cards
- [ ] Create 6 card visuals with specifications
- [ ] Apply conditional formatting rules
- [ ] Add trend indicators (custom visuals if needed)
- [ ] Configure tooltips

### Charts
- [ ] Build Top 10 Assets bar chart with Others aggregation
- [ ] Build Country donut chart
- [ ] Build Asset Class donut chart
- [ ] Add reference lines and annotations

### Matrix
- [ ] Configure row hierarchy (4 levels)
- [ ] Apply dispatcher pattern with Ref_Calculations
- [ ] Set up conditional formatting
- [ ] Enable drill-through to lease detail

### Insights
- [ ] Create DAX measures for smart narratives
- [ ] Build insight banner with conditional visibility
- [ ] Test all threshold conditions

### Interactivity
- [ ] Configure slicers with styling
- [ ] Set up cross-filtering behavior
- [ ] Create bookmarks (Summary/Detail/Print)
- [ ] Test filter reset button

### Mobile
- [ ] Create phone layout
- [ ] Test on mobile devices
- [ ] Verify touch interactions

### Export
- [ ] Configure Excel export columns
- [ ] Test PDF rendering
- [ ] Verify PowerPoint export quality

### Quality Assurance
- [ ] Compare with original specifications
- [ ] Validate measure calculations
- [ ] Performance testing (< 3s load time)
- [ ] Accessibility check (contrast, alt text)

---

*Document Version: 2.0*
*Created: January 15, 2026*
*Author: Claude AI Assistant for ACS DataSolutions*
*Based on: Real Estate Brand Guidelines, JLL/CBRE Best Practices, EPRA Standards*
