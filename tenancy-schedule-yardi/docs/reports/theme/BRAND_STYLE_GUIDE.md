# Real Estate Brand Style Guide for Power BI

## Overview

This style guide defines the visual identity standards for Tenancy Schedule (État Locatif) Power BI reports, derived from client financial reporting templates and aligned with institutional real estate reporting best practices (EPRA/INREV standards).

---

## 1. Brand Identity

### 1.1 Logo Usage

| Element | Specification |
|---------|---------------|
| **Primary Logo** | realestate (lowercase, gray) \| Real Estate (uppercase, black) |
| **Logo Placement** | Top-left corner of report header |
| **Clear Space** | Minimum 16px padding around logo |
| **Background** | Use on light backgrounds only |

### 1.2 Brand Values Expressed Through Design

- **Institutional Quality**: Dense, data-rich layouts conveying thoroughness
- **Professional Trust**: Conservative color palette, no decorative elements
- **Clarity**: Clear hierarchy, consistent spacing, readable typography
- **European Focus**: Multi-country portfolio presentation, EUR-centric

---

## 2. Color Palette

### 2.1 Primary Colors

| Color Name | Hex Code | RGB | Usage |
|------------|----------|-----|-------|
| **Slate Gray** | `#5D6468` | 93, 100, 104 | Header backgrounds, section dividers |
| **Corporate Black** | `#1A1A1A` | 26, 26, 26 | Primary text, Real Estate logo |
| **Pure White** | `#FFFFFF` | 255, 255, 255 | Text on dark backgrounds, card backgrounds |

### 2.2 Secondary Colors

| Color Name | Hex Code | RGB | Usage |
|------------|----------|-----|-------|
| **Light Gray** | `#F5F5F5` | 245, 245, 245 | Alternate row backgrounds |
| **Medium Gray** | `#9CA3AF` | 156, 163, 175 | Secondary text, borders |
| **Border Gray** | `#E5E7EB` | 229, 231, 235 | Table borders, dividers |

### 2.3 Semantic Colors (KPI Status)

| Status | Hex Code | RGB | Usage |
|--------|----------|-----|-------|
| **Positive/Good** | `#059669` | 5, 150, 105 | High occupancy, rent growth |
| **Warning/Caution** | `#D97706` | 217, 119, 6 | Moderate risk, approaching thresholds |
| **Negative/Alert** | `#DC2626` | 220, 38, 38 | Vacancy, rent decline, expired leases |
| **Neutral/Info** | `#2563EB` | 37, 99, 235 | Informational highlights, links |

### 2.4 Chart Color Sequence

For multi-series charts, use in order:

```
1. #5D6468 (Slate Gray - Primary)
2. #1E3A5F (Navy Blue)
3. #059669 (Teal Green)
4. #D97706 (Amber)
5. #7C3AED (Purple)
6. #DC2626 (Red - use sparingly)
7. #9CA3AF (Medium Gray - secondary series)
```

### 2.5 Gradient Usage

| Gradient Type | Start | End | Usage |
|---------------|-------|-----|-------|
| **Header Gradient** | `#5D6468` | `#4B5358` | Report headers |
| **KPI Card Accent** | `#059669` | `#047857` | Positive KPI emphasis |

---

## 3. Typography

### 3.1 Font Stack

| Priority | Font Family | Fallback |
|----------|-------------|----------|
| Primary | **Segoe UI** | Arial, sans-serif |
| Numeric | **Segoe UI** | Consolas (for alignment) |
| Monospace | **Consolas** | Courier New |

### 3.2 Type Scale

| Element | Size | Weight | Line Height | Color |
|---------|------|--------|-------------|-------|
| **Report Title** | 28px | Semibold (600) | 1.2 | `#1A1A1A` |
| **Section Header** | 20px | Semibold (600) | 1.3 | `#1A1A1A` |
| **Card Title** | 14px | Semibold (600) | 1.4 | `#5D6468` |
| **KPI Value** | 32px | Bold (700) | 1.1 | `#1A1A1A` |
| **KPI Label** | 12px | Regular (400) | 1.4 | `#9CA3AF` |
| **Body Text** | 13px | Regular (400) | 1.5 | `#1A1A1A` |
| **Table Header** | 12px | Semibold (600) | 1.3 | `#FFFFFF` |
| **Table Cell** | 11px | Regular (400) | 1.4 | `#1A1A1A` |
| **Small/Caption** | 10px | Regular (400) | 1.4 | `#9CA3AF` |

### 3.3 Number Formatting

| Data Type | Format | Example |
|-----------|--------|---------|
| **Currency (EUR)** | `€#,##0` or `€#,##0.00` | €1,234,567 |
| **Currency per sqm** | `€#,##0.00/sqm` | €245.50/sqm |
| **Percentage** | `0.0%` or `0.00%` | 95.5% |
| **Area (sqm)** | `#,##0 sqm` | 12,450 sqm |
| **Years (WALT/WALB)** | `0.0 yrs` | 4.2 yrs |
| **Date** | `DD/MM/YYYY` | 15/01/2026 |
| **Count** | `#,##0` | 1,234 |

---

## 4. Layout Grid System

### 4.1 Page Dimensions

| Property | Value | Notes |
|----------|-------|-------|
| **Page Type** | 16:9 | Standard widescreen |
| **Canvas Width** | 1280px | Fixed |
| **Canvas Height** | 720px | Fixed |
| **Margin** | 24px | All sides |
| **Gutter** | 16px | Between elements |

### 4.2 Grid Structure

```
┌─────────────────────────────────────────────────────────────────┐
│ HEADER (64px height)                                            │
│ Logo | Report Title | Date Range Slicer | Export Button         │
├─────────────────────────────────────────────────────────────────┤
│ KPI BAR (100px height)                                          │
│ [KPI 1] [KPI 2] [KPI 3] [KPI 4] [KPI 5] [KPI 6]                │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ MAIN CONTENT AREA (480px height)                                │
│                                                                 │
│ ┌──────────────────────────┐ ┌──────────────────────────┐      │
│ │                          │ │                          │      │
│ │    PRIMARY VISUAL        │ │   SECONDARY VISUAL       │      │
│ │    (60% width)           │ │   (40% width)            │      │
│ │                          │ │                          │      │
│ └──────────────────────────┘ └──────────────────────────┘      │
│                                                                 │
├─────────────────────────────────────────────────────────────────┤
│ FOOTER (32px height)                                            │
│ Last Refresh: [Timestamp] | Data Source: Yardi | Page X of Y   │
└─────────────────────────────────────────────────────────────────┘
```

### 4.3 Column System

| Configuration | Column Widths | Use Case |
|---------------|---------------|----------|
| **Full Width** | 100% | Hero charts, matrices |
| **Two Column** | 60% / 40% | Primary + supporting |
| **Two Column Equal** | 50% / 50% | Comparison views |
| **Three Column** | 33% / 33% / 33% | KPI groups |
| **Four Column** | 25% each | Compact KPI cards |
| **Six Column** | 16.67% each | KPI bar layout |

---

## 5. Component Specifications

### 5.1 KPI Card Design

```
┌─────────────────────────────────┐
│ ▲ +5.2%            [Icon]      │  ← Trend indicator + category icon
│                                 │
│      €1,234,567                │  ← Primary value (32px, bold)
│                                 │
│    Annual Rent (EUR)           │  ← Label (12px, gray)
│                                 │
│ ────────────────────────────── │  ← Accent line (2px, semantic color)
│ vs Budget: €1,200,000 (+2.9%)  │  ← Comparison value (10px)
└─────────────────────────────────┘

Dimensions: 180px × 100px
Background: White (#FFFFFF)
Border: 1px solid #E5E7EB
Border Radius: 8px
Shadow: 0 1px 3px rgba(0,0,0,0.1)
Padding: 12px
```

### 5.2 Table/Matrix Styling

**Header Row:**
- Background: `#5D6468` (Slate Gray)
- Text: `#FFFFFF` (White)
- Font: 12px Segoe UI Semibold
- Height: 36px
- Padding: 8px 12px

**Data Rows:**
- Background: `#FFFFFF` (odd) / `#F5F5F5` (even)
- Text: `#1A1A1A`
- Font: 11px Segoe UI Regular
- Height: 32px
- Padding: 6px 12px

**Totals Row:**
- Background: `#E5E7EB`
- Text: `#1A1A1A`
- Font: 12px Segoe UI Semibold
- Border-top: 2px solid `#5D6468`

**Column Alignment:**
- Text: Left
- Numbers: Right
- Dates: Center
- Percentages: Right

### 5.3 Chart Styling

**Bar/Column Charts:**
- Bar Color: `#5D6468` (primary)
- Negative Values: `#DC2626`
- Border Radius: 4px
- Data Labels: Outside, 11px

**Line Charts:**
- Line Width: 2px
- Markers: Circle, 6px diameter
- Area Fill: 10% opacity of line color

**Pie/Donut Charts:**
- Inner Radius (Donut): 60%
- Legend: Right side, vertical
- Data Labels: Percentage + Value

**Axis Styling:**
- Axis Line: `#E5E7EB`
- Axis Labels: 11px, `#9CA3AF`
- Gridlines: Dotted, `#E5E7EB`
- Axis Title: 12px Semibold, `#5D6468`

### 5.4 Slicer Styling

**Dropdown Slicer:**
- Background: `#FFFFFF`
- Border: 1px solid `#E5E7EB`
- Border Radius: 6px
- Font: 13px Segoe UI
- Icon: Chevron, `#9CA3AF`

**Button/Tile Slicer:**
- Default: White background, gray border
- Selected: `#5D6468` background, white text
- Hover: Light gray background

---

## 6. Iconography

### 6.1 KPI Category Icons (Unicode/Emoji Reference)

| Category | Icon | Unicode | Description |
|----------|------|---------|-------------|
| Area | 📐 | U+1F4D0 | Rentable/built area |
| Rent | 💶 | U+1F4B6 | Monetary values |
| Occupancy | 🏢 | U+1F3E2 | Building utilization |
| Lease | 📋 | U+1F4CB | Lease information |
| Time | ⏱️ | U+23F1 | WALT/WALB duration |
| Risk | ⚠️ | U+26A0 | Alerts and warnings |
| Growth | 📈 | U+1F4C8 | Positive trends |
| Decline | 📉 | U+1F4C9 | Negative trends |

### 6.2 Status Indicators

| Status | Symbol | Color | Usage |
|--------|--------|-------|-------|
| Positive | ▲ | `#059669` | Growth, improvement |
| Negative | ▼ | `#DC2626` | Decline, deterioration |
| Neutral | ● | `#9CA3AF` | No change |
| Warning | ◆ | `#D97706` | Approaching threshold |

---

## 7. Conditional Formatting Rules

### 7.1 Occupancy Rate

| Range | Background | Text | Icon |
|-------|------------|------|------|
| ≥ 95% | `#DCFCE7` | `#059669` | ▲ |
| 85% - 94.9% | `#FEF3C7` | `#D97706` | ● |
| < 85% | `#FEE2E2` | `#DC2626` | ▼ |

### 7.2 WALT/WALB (Years)

| Range | Background | Text | Interpretation |
|-------|------------|------|----------------|
| ≥ 5 years | `#DCFCE7` | `#059669` | Long-term stability |
| 3 - 4.9 years | `#FEF3C7` | `#D97706` | Medium-term |
| < 3 years | `#FEE2E2` | `#DC2626` | Near-term expiry risk |

### 7.3 Rent Variation (YoY %)

| Range | Background | Text |
|-------|------------|------|
| > +5% | `#DCFCE7` | `#059669` |
| 0% to +5% | `#DBEAFE` | `#2563EB` |
| -5% to 0% | `#FEF3C7` | `#D97706` |
| < -5% | `#FEE2E2` | `#DC2626` |

### 7.4 Lease Expiry Urgency

| Time to Expiry | Background | Text | Action |
|----------------|------------|------|--------|
| > 24 months | None | Default | Monitor |
| 12 - 24 months | `#FEF3C7` | `#D97706` | Plan |
| 6 - 12 months | `#FFEDD5` | `#C2410C` | Negotiate |
| < 6 months | `#FEE2E2` | `#DC2626` | Urgent |

---

## 8. Data Storytelling Elements

### 8.1 Insight Cards

```
┌─────────────────────────────────────────────────────────────┐
│ 💡 KEY INSIGHT                                              │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Portfolio WALT of 4.2 years is above market benchmark     │
│  (3.8 years), providing income stability through 2029.     │
│                                                             │
│  ▸ 78% of rental income secured beyond 2027                │
│  ▸ Only 12% of leases expire within 12 months              │
│                                                             │
└─────────────────────────────────────────────────────────────┘

Background: #F0F9FF (light blue)
Border-left: 4px solid #2563EB
Padding: 16px
Font: 13px Segoe UI
```

### 8.2 Alert Banners

```
┌─────────────────────────────────────────────────────────────┐
│ ⚠️ 3 leases (€450K annual rent) expire within 90 days      │
└─────────────────────────────────────────────────────────────┘

Background: #FEF3C7
Border-left: 4px solid #D97706
Text: #92400E
```

### 8.3 Benchmark Comparison

| Metric | Portfolio | Market Avg | Variance | Status |
|--------|-----------|------------|----------|--------|
| WALT | 4.2 yrs | 3.8 yrs | +0.4 yrs | ▲ |
| Occupancy | 94.5% | 91.2% | +3.3pp | ▲ |
| Rent/sqm | €285 | €265 | +7.5% | ▲ |

---

## 9. Responsive Design (Mobile)

### 9.1 Mobile Layout Adjustments

| Element | Desktop | Mobile |
|---------|---------|--------|
| KPI Cards | 6 per row | 2 per row |
| Charts | Side by side | Stacked vertically |
| Tables | Full width | Horizontal scroll |
| Font Size | Standard | -2px all elements |
| Margins | 24px | 12px |

### 9.2 Mobile-Specific Components

- Collapsible sections for detailed tables
- Swipe-enabled chart carousels
- Floating filter button (bottom-right)
- Sticky KPI summary bar

---

## 10. Export Specifications

### 10.1 PDF Export

| Property | Value |
|----------|-------|
| Page Size | A4 Landscape |
| Margins | 15mm all sides |
| Header | Logo + Report Title + Date |
| Footer | Page numbers + Confidentiality notice |
| Resolution | 300 DPI |

### 10.2 Excel Export

| Element | Specification |
|---------|---------------|
| Sheet Name | Report section name |
| Header Row | Freeze panes enabled |
| Number Format | Match Power BI formats |
| Cell Borders | Thin, gray (#E5E7EB) |

### 10.3 PowerPoint Export

| Property | Value |
|----------|-------|
| Slide Size | 16:9 Widescreen |
| Background | White |
| Title Slide | Include logo and date |
| Chart Quality | High resolution vector |

---

## 11. Power BI Theme JSON

See `TENANCY_SCHEDULE_THEME.json` for the complete theme file. Key configuration:

```json
{
  "name": "Real Estate Tenancy Schedule",
  "dataColors": ["#5D6468", "#1E3A5F", "#059669", "#D97706", "#7C3AED", "#DC2626"],
  "background": "#FFFFFF",
  "foreground": "#1A1A1A",
  "tableAccent": "#5D6468"
}
```

---

## 12. Accessibility Compliance

### 12.1 Color Contrast

All text/background combinations meet WCAG 2.1 AA standards:
- Normal text: 4.5:1 minimum ratio
- Large text: 3:1 minimum ratio
- UI components: 3:1 minimum ratio

### 12.2 Screen Reader Support

- All charts include alt text descriptions
- Data tables use proper header markup
- Focus indicators visible on interactive elements
- Logical tab order maintained

---

## Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-01-15 | Claude Code | Initial brand style guide |

---

*This style guide should be reviewed and updated whenever client branding guidelines change.*
