Use the following skills for this task:
kpi-dashboard-design
frontend-design
ux-researcher-designer
theme-factory
if you do not see one of them install it

also use all needed mcp



## Context
I have generated initial Tenancy Schedule report specifications (TENANCY_SCHEDULE_REPORTS_SPECIFICATIONS.md). I now need you to enhance each report individually with:
- Professional visual design aligned with client branding
- Advanced data storytelling
- Market best practices from comparable Real Estate reporting solutions

## Reference Documents
1. **Current specifications**: TENANCY_SCHEDULE_REPORTS_SPECIFICATIONS.md 
2. **Client financial reporting template** folder: - Analyse and Extract taxonomy, KPI, the visual identity, color palette, typography, and layout patterns from these documents

## Instructions

### Phase 0: Brand Identity Extraction
Before enhancing any report:

1. **Analyze the client's financial report** to extract:
   - Primary and secondary colors (hex codes)
   - Typography (headings, body text, KPI fonts)
   - Logo usage and placement
   - Chart styling (bar colors, line styles, grid patterns)
   - Table formatting (header styles, alternating rows, borders)
   - White space and margin conventions
   - Icon style if any

2. **Create a Brand Style Guide** for Power BI:
Client Brand Guide for Power BI
Color Palette
UsageColor NameHex CodeRGBPrimary...#XXXXXX...Secondary...#XXXXXX...Accent...#XXXXXX...Positive...#XXXXXX...Negative...#XXXXXX...Neutral...#XXXXXX...
Typography

Report title: [Font], [Size], [Weight]
Section headers: [Font], [Size], [Weight]
KPI values: [Font], [Size], [Weight]
Table headers: [Font], [Size], [Weight]
Body text: [Font], [Size], [Weight]

Visual Styling

Chart background: ...
Gridlines: ...
Data labels: ...
Legend position: ...

Layout Grid

Margins: ...
Gutter: ...
Card spacing: ...


### Phase 1: Market Research
For each report, search the web for:

1. **Comparable Tenancy Schedule reports** from:
   - CBRE, JLL, Cushman & Wakefield, Savills, Knight Frank
   - INREV reporting standards
   - EPRA best practices guidelines
   - Real Capital Analytics dashboards
   - Yardi, MRI Software, Argus Enterprise screenshots

2. **Power BI Real Estate dashboard examples** on:
   - Microsoft AppSource
   - Power BI Community gallery
   - Dribbble / Behance for UI inspiration

3. **Document findings**:
   - Screenshot references (describe what you found)
   - Best practices identified
   - Innovative visualizations worth adopting
   - Industry-standard KPI presentations

---

## Report Enhancement Process

### For EACH of the 5 reports, complete the following:

---

## Enhanced Report [N]: [Report Name]

### A. Market Benchmark Analysis
Sources consulted:

[Source 1]: [Key insight]
[Source 2]: [Key insight]
[Source 3]: [Key insight]

Best practices identified:

...
...
...

Innovations to adopt:

...


### B. Enhanced Visual Design

#### B.1 Page Layout (1920x1080 canvas)
Create a detailed wireframe with exact positioning:
┌────────────────────────────────────────────────────────────────┐
│ HEADER BAR (height: 60px)                                      │
│ [Logo] [Report Title] [Date Range Slicer] [Asset Filter]       │
├────────────────────────────────────────────────────────────────┤
│ KPI STRIP (height: 120px)                                      │
│ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐   │
│ │ KPI 1   │ │ KPI 2   │ │ KPI 3   │ │ KPI 4   │ │ KPI 5   │   │
│ │ [value] │ │ [value] │ │ [value] │ │ [value] │ │ [value] │   │
│ │ [trend] │ │ [trend] │ │ [trend] │ │ [trend] │ │ [trend] │   │
│ └─────────┘ └─────────┘ └─────────┘ └─────────┘ └─────────┘   │
├───────────────────────────────┬────────────────────────────────┤
│ MAIN VISUAL AREA              │ SECONDARY VISUAL               │
│ (width: 60%)                  │ (width: 40%)                   │
│                               │                                │
│ [Detailed specifications]     │ [Detailed specifications]      │
│                               │                                │
├───────────────────────────────┴────────────────────────────────┤
│ DETAIL TABLE (height: 300px, scrollable)                       │
│ [Column specifications with widths]                            │
└────────────────────────────────────────────────────────────────┘

#### B.2 KPI Card Design
For each KPI card, specify:
┌─────────────────────────┐
│ [Icon]  KPI Label       │  <- Font: [spec], Color: [hex]
│                         │
│    1,234,567 €          │  <- Font: [spec], Size: [px], Color: [hex]
│                         │
│    ▲ +5.2% vs LY        │  <- Conditional color, sparkline option
│    Target: 1,200,000    │  <- Secondary metric
└─────────────────────────┘
Conditional formatting rules:

Green (#XXXXXX): when value > target
Amber (#XXXXXX): when value within 5% of target
Red (#XXXXXX): when value < 95% of target


#### B.3 Chart Specifications
For each chart, provide:
Chart: [Name]
Type: [Power BI visual type]
Dimensions: [width] x [height] px
Data configuration:

Axis: [field], format: [spec]
Values: [measure], format: [spec]
Legend: [field] if applicable
Sort: [field], [asc/desc]

Styling:

Bar/Line color: [hex] or conditional
Data labels: [yes/no], position: [spec]
Gridlines: [spec]
Reference lines: [if applicable]

Interactions:

Cross-filter: [yes/no]
Drill-through to: [page name]
Tooltip: [custom tooltip page or default]


#### B.4 Table/Matrix Design
Column specifications:
Column NameWidth (px)AlignmentFormatConditional FormatAsset150LeftTextNoneTenant200LeftTextNoneLease End100CenterDateRed if < 12 monthsPassing Rent120Right€#,##0Data bars...............
Row formatting:

Header: Background [hex], Font [spec]
Alternating rows: [hex1] / [hex2]
Totals row: Bold, Background [hex]
Row height: [px]


### C. Data Storytelling Enhancement

#### C.1 Narrative Flow

Opening hook: [What's the first thing the user should notice?]
Context setting: [What filters/parameters frame the data?]
Key insight #1: [Primary finding]
Key insight #2: [Secondary finding]
Call to action: [What decision should this inform?]


#### C.2 Annotation Strategy
Smart narratives to include:

Dynamic text box: "As of [date], the portfolio comprises [X] assets
with [Y] active leases generating [Z]€ in annual passing rent."

Key callouts:

[Describe callout boxes highlighting critical data points]

Insight triggers:

When WALT < 3 years: Display warning banner
When vacancy > 10%: Highlight in executive summary
When top tenant > 25%: Show concentration risk alert


#### C.3 Drill-through & Navigation
Navigation structure:
[Page Name]
├── Drill-through to: [Target page] on [field]
├── Button: [Label] -> [Destination]
└── Bookmark: [Name] for [use case]
Tooltip pages:

[Tooltip name]: Shows [content] when hovering [element]


### D. Enhanced DAX Measures
```dax
// Provide optimized DAX with:
// - Clear naming convention
// - Comments explaining business logic
// - Error handling
// - Performance optimization

[Measure Name] = 
VAR _variable = [calculation]
RETURN
    IF(
        ISBLANK(_variable),
        0,
        _variable
    )
```

### E. Mobile Layout
Specify responsive design for mobile view:

KPI cards: [arrangement]
Charts: [which to show/hide]
Tables: [column priority]


### F. Export Configuration

Excel export: [columns to include]
PDF export: [page size, orientation]
PowerPoint: [slide layout]


---

## Execution Order

Process reports in this sequence:
1. **Report 1: Tenancy Schedule Overview** (foundation report)
2. **Report 4: Rental Income & Reversionary Potential** (revenue focus)
3. **Report 2: Lease Expiry Profile & WALT Analysis** (risk focus)
4. **Report 3: Vacancy & Occupancy Analysis** (operations focus)
5. **Report 5: Tenant Concentration & Credit Risk** (risk management)

For each report:
1. Conduct market research first
2. Apply client brand guidelines
3. Generate enhanced specifications
4. Provide complete DAX code
5. Create Power BI theme JSON snippet for that page

## Output Format
For each report, generate:
1. **Enhanced specification document** (Markdown)
2. **Power BI theme JSON** (for consistent styling)
3. **Sample DAX measures** (ready to paste)
4. **Mockup description** (detailed enough for implementation)

## Quality Checklist
Before finalizing each report, verify:
- [ ] Brand colors consistently applied
- [ ] Typography matches client template
- [ ] KPIs follow Real Estate industry standards
- [ ] Conditional formatting highlights risks
- [ ] Navigation is intuitive
- [ ] Mobile view is functional
- [ ] Export options configured
- [ ] Storytelling flow is logical
- [ ] All DAX measures are optimized
- [ ] Accessibility standards met (contrast ratios, alt text)

---

## Start with Report 1
Begin by enhancing **Report 1: Tenancy Schedule Overview**.

Search the web for best-in-class Tenancy Schedule examples, then apply the client's brand identity to create a comprehensive enhanced specification.
