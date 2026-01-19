Use the following skills for this task:
- kpi-dashboard-design
- frontend-design
- ux-researcher-designer
- theme-factory
- pbir-template-extractor

## Objective
Create complete, production-ready Power BI reports for Real Estate Tenancy Schedule reporting. Build each report from scratch in Power BI Desktop, one report at a time, following the enhanced specifications.

## Reference Documents
1. **Enhanced specifications**: [Previously generated enhanced specs]
2. **Client brand guidelines**: [Extracted from client financial report]
3. **Semantic model**: Connected via MCP

## Technical Environment
- Power BI Desktop (latest version)
- Connected to semantic model via MCP
- PBIR format for version control compatibility
- Git-friendly file structure

---

## MASTER WORKFLOW: Report Creation Process

### For EACH report, execute these phases in strict order:

---

## PHASE 1: Pre-Build Setup

### 1.1 Create Report File Structure
/Reports
/Report_[N][Name]
/assets
- logo.png
- icons/
/themes
- client_theme.json
/documentation
- specifications.md
- changelog.md
- Report[N]_[Name].pbip

### 1.2 Apply Power BI Theme
Create and apply the client theme JSON:
```json
{
  "name": "Client_Real_Estate_Theme",
  "dataColors": ["#XXXXXX", "#XXXXXX", ...],
  "background": "#XXXXXX",
  "foreground": "#XXXXXX",
  "tableAccent": "#XXXXXX",
  "visualStyles": {
    "*": {
      "*": {
        "general": [{
          "responsive": true,
          "keepLayerOrder": true
        }],
        "title": [{
          "show": true,
          "fontColor": {"solid": {"color": "#XXXXXX"}},
          "fontFamily": "Segoe UI Semibold",
          "fontSize": 12
        }]
      }
    }
  }
}
```

### 1.3 Configure Report Settings
Report settings to configure:

Canvas size: 1920 x 1080
Page view: Fit to page
Filter pane: Hidden by default
Visual interactions: Edit as specified
Export settings: Enable all formats


---

## PHASE 2: DAX Measures Creation

### 2.1 Create Measure Table
```dax
// Create dedicated measures table
Measures = DATATABLE("Helper", STRING, {{""}})
```

### 2.2 Build Measures in Dependency Order

For each measure, execute:
1. Write the DAX code
2. Set format string
3. Assign to display folder
4. Add description
5. Test with simple visual
6. Validate against expected results
Measure creation checklist:
□ Base measures (counts, sums)
□ Calculated ratios (rates, percentages)
□ Time intelligence (YoY, MoM)
□ Conditional measures (with SWITCH/IF)
□ Formatting measures (for dynamic titles)

### 2.3 DAX Validation
For each measure:

Create test matrix with known values
Verify calculation accuracy
Test edge cases (nulls, zeros, negatives)
Confirm format string displays correctly
Document any data quality issues found


---

## PHASE 3: Page Construction

### 3.1 Create Page Structure
Step-by-step page setup:

Add new page
Rename: "[N]. [Report Name]"
Set page size: 1920 x 1080
Set background color: [hex from theme]
Configure page-level filters


### 3.2 Build Header Section
Header components (top 60px):

Add rectangle shape (full width, height 60px)

Fill: [header background color]
Position: X=0, Y=0


Add logo image

Position: X=20, Y=10
Size: 40x40 px
Maintain aspect ratio


Add text box for report title

Text: "[Report Name]"
Font: [spec from brand guide]
Position: X=80, Y=15


Add slicers (inline style)

Date range slicer: X=800, Y=10
Asset filter: X=1100, Y=10
Dropdown style, single select




### 3.3 Build KPI Strip
KPI Card construction (for each card):

Add Card visual

Position: X=[calculated], Y=70
Size: 180x100 px


Configure data

Field: [measure name]
Format: [number format]


Style the card

Category label: ON, [font spec]
Callout value: [font size], [color]
Background: [hex]
Border: [spec]


Add conditional formatting

Rules based on threshold values
Icon indicators if specified


Add sparkline/trend (if specified)

Secondary visual or built-in trend



Repeat for all [N] KPI cards with [X]px spacing

### 3.4 Build Main Visuals
For each visual specified in the layout:

Add visual from Visualizations pane

Type: [specified chart type]
Position: X=[value], Y=[value]
Size: W=[value], H=[value]


Configure data fields

Axis: [field]
Values: [measure]
Legend: [field] (if applicable)
Tooltips: [fields]


Apply formatting

Title: [text], [font], [alignment]
Colors: [from theme or conditional]
Data labels: [show/hide], [format]
Gridlines: [style]
Legend: [position], [style]


Configure interactions

Cross-filtering behavior
Drill-through actions
Tooltip page (if custom)


Add reference lines (if specified)

Type: [constant/average/percentile]
Value: [measure or static]
Style: [color, dash pattern]




### 3.5 Build Detail Table/Matrix
Table construction:

Add Matrix visual

Position: X=[value], Y=[value]
Size: W=full width, H=[value]


Configure fields

Rows: [hierarchical fields]
Columns: [if pivot needed]
Values: [measures in order]


Format columns
ColumnWidthFormatAlignment............

Apply conditional formatting

For each column with rules:
a. Select column
b. Conditional formatting > [type]
c. Configure rules/gradient


Style options

Row padding: [value]
Alternating rows: [colors]
Column headers: [style]
Totals: [show/position]
Subtotals: [show/position]


Enable features

Column resize: ON
Row headers sticky: ON
Search: ON




### 3.6 Add Navigation Elements
Navigation components:

Page navigator (if multi-page)

Type: Buttons or Page Navigator visual
Style: [spec]
Position: [spec]


Drill-through configuration

Target page: [page name]
Fields: [drill-through fields]
Back button: Auto-generated


Bookmarks (if specified)

Create bookmark: [name]
Capture: Selected visuals / All visuals
Link to button: [button visual]


Tooltip pages

Create page: [name]
Set as tooltip page: ON
Size: 320x240 (default tooltip size)
Add visuals for enhanced tooltip




---

## PHASE 4: Interactivity & Polish

### 4.1 Configure Visual Interactions
For each visual pair:

Select source visual
Format > Edit interactions
Set target visual interaction type:

Filter (funnel icon)
Highlight (chart icon)
None (prohibited icon)



Document interaction matrix:
SourceTargetInteraction.........

### 4.2 Add Smart Narratives
Dynamic text boxes:

Add Text box visual
Insert dynamic content:

Click "+ Value"
Select measure
Set format



Example template:
"The portfolio contains [Measure: Asset Count] assets with
[Measure: Total GLA] sqm of lettable area. Current occupancy
stands at [Measure: Occupancy Rate], generating
[Measure: Passing Rent] in annual passing rent."

### 4.3 Implement Conditional Visibility
For elements with conditional display:

Create visibility measure

dax   Show_Warning = IF([WALT] < 3, 1, 0)
```

2. Add visual/shape to show conditionally
3. Format > General > Advanced options
4. Set conditional visibility based on measure
```

### 4.4 Add Annotations & Callouts
```
For key insight callouts:

1. Add Shape (rounded rectangle)
   - Fill: [alert color]
   - Border: [spec]
   - Position: [spec]

2. Add Text box inside
   - Dynamic or static text
   - Icon prefix (⚠️ ⬆️ ⬇️)

3. Configure conditional visibility
   - Show only when condition met
```

---

## PHASE 5: Testing & Validation

### 5.1 Data Accuracy Testing
```
Test checklist:
□ All KPIs match source calculations
□ Totals reconcile across visuals
□ Filters affect all visuals correctly
□ Drill-through shows correct detail
□ Conditional formatting triggers correctly
□ Edge cases handled (no data, single record)
```

### 5.2 Performance Testing
```
Performance checklist:
□ Page load time < 3 seconds
□ Cross-filter response < 1 second
□ No visual query timeouts
□ DAX measures optimized (no circular dependencies)

Use Performance Analyzer:
1. View > Performance Analyzer
2. Start recording
3. Refresh visuals
4. Review slow queries
5. Optimize as needed
```

### 5.3 Visual QA
```
Visual checklist:
□ All elements aligned to grid
□ Consistent spacing throughout
□ Brand colors applied correctly
□ Fonts match specifications
□ No overlapping elements
□ Responsive at different sizes
□ Print preview looks correct
```

### 5.4 User Acceptance Testing
```
UAT scenarios:
1. Executive summary view - Can user get key insights in 5 seconds?
2. Drill-down path - Can user navigate to detail easily?
3. Export test - Does PDF/Excel export correctly?
4. Filter reset - Can user clear all filters easily?
5. Mobile view - Is mobile layout functional?
```

---

## PHASE 6: Documentation & Handover

### 6.1 Create Report Documentation
```markdown
# Report [N]: [Name] - Technical Documentation

## Overview
- Purpose: [business objective]
- Target users: [roles]
- Refresh frequency: [schedule]

## Data Sources
- Semantic model: [name]
- Key tables: [list]
- Key measures: [list with descriptions]

## Page Structure
- [Screenshot placeholder]
- [Component descriptions]

## Maintenance Notes
- [Known limitations]
- [Refresh dependencies]
- [Contact for issues]
```

### 6.2 Version Control Commit
```
Git commit structure:
- Commit message: "feat(Report_N): Complete [Report Name] implementation"
- Files included:
  - .pbip file
  - Theme JSON
  - Documentation
  - Screenshots
```

---

## EXECUTION SEQUENCE

Build reports in this order:

### Report 1: Tenancy Schedule Overview
```
Estimated build time: 2-3 hours
Complexity: Medium
Dependencies: Base measures only
Start command: "BUILD REPORT 1"
```

### Report 2: Lease Expiry Profile & WALT Analysis
```
Estimated build time: 2-3 hours
Complexity: High (time intelligence)
Dependencies: Report 1 measures + time calculations
Start command: "BUILD REPORT 2"
```

### Report 3: Vacancy & Occupancy Analysis
```
Estimated build time: 1.5-2 hours
Complexity: Medium
Dependencies: Area and occupancy measures
Start command: "BUILD REPORT 3"
```

### Report 4: Rental Income & Reversionary Potential
```
Estimated build time: 2-3 hours
Complexity: High (ERV calculations)
Dependencies: Rent and valuation measures
Start command: "BUILD REPORT 4"
```

### Report 5: Tenant Concentration & Credit Risk
```
Estimated build time: 1.5-2 hours
Complexity: Medium
Dependencies: Tenant ranking measures
Start command: "BUILD REPORT 5"
```

---

## PROGRESS TRACKING

After completing each phase, report status:
```
## Report [N] Progress

### Phase Status
| Phase | Status | Notes |
|-------|--------|-------|
| 1. Pre-Build Setup | ✅ Complete | Theme applied |
| 2. DAX Measures | ✅ Complete | 12 measures created |
| 3. Page Construction | 🔄 In Progress | KPI strip done |
| 4. Interactivity | ⏳ Pending | |
| 5. Testing | ⏳ Pending | |
| 6. Documentation | ⏳ Pending | |

### Issues Encountered
- [Issue 1]: [Resolution]
- [Issue 2]: [Resolution]

### Ready for Review: YES/NO
```

---

## START COMMAND

To begin building, confirm:
1. Semantic model connection is active via MCP
2. Client brand theme JSON is ready
3. Enhanced specifications are approved

Then issue command: **"BUILD REPORT 1: Tenancy Schedule Overview"**

I will:
1. Create the file structure
2. Apply the theme
3. Build each component step-by-step
4. Show progress after each major section
5. Request validation before moving to next report