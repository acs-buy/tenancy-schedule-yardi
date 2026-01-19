"""
YAML to Excel Data Dictionary Converter
Converts data_dictionary.yaml to an Excel workbook with multiple sheets.
"""

import yaml
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# Paths
SCRIPT_DIR = Path(__file__).parent
PROJECT_DIR = SCRIPT_DIR.parent
YAML_PATH = PROJECT_DIR / "docs" / "schema" / "data_dictionary.yaml"
OUTPUT_PATH = PROJECT_DIR / "docs" / "DATA_DICTIONARY.xlsx"

# Styles
HEADER_FONT = Font(bold=True, color="FFFFFF")
HEADER_FILL = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
SUBHEADER_FILL = PatternFill(start_color="5B9BD5", end_color="5B9BD5", fill_type="solid")
TABLE_NAME_FILL = PatternFill(start_color="D6DCE5", end_color="D6DCE5", fill_type="solid")
THIN_BORDER = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

def load_yaml():
    """Load the YAML data dictionary."""
    with open(YAML_PATH, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def apply_header_style(cell):
    """Apply header styling to a cell."""
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL
    cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    cell.border = THIN_BORDER

def apply_cell_style(cell, wrap=False):
    """Apply standard cell styling."""
    cell.border = THIN_BORDER
    cell.alignment = Alignment(vertical='top', wrap_text=wrap)

def set_column_widths(ws, widths):
    """Set column widths for a worksheet."""
    for i, width in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = width

def create_overview_sheet(wb, data):
    """Create the Overview sheet."""
    ws = wb.active
    ws.title = "Overview"

    # Project info
    headers = ["Attribute", "Value"]
    ws.append(headers)
    for cell in ws[1]:
        apply_header_style(cell)

    meta = data.get('metadata', {})
    rows = [
        ("Project Name", meta.get('project_name', '')),
        ("Description (EN)", meta.get('description', '')),
        ("Description (FR)", meta.get('description_fr', '')),
        ("Version", meta.get('version', '')),
        ("Base Currency", meta.get('base_currency', '')),
        ("Supported Countries", ", ".join(meta.get('supported_countries', []))),
        ("Source System", meta.get('source_system', '')),
        ("Data Refresh", meta.get('data_refresh', '')),
    ]

    for row in rows:
        ws.append(row)
        for cell in ws[ws.max_row]:
            apply_cell_style(cell)

    set_column_widths(ws, [25, 60])

def create_tables_sheet(wb, data, table_type, sheet_name):
    """Create a sheet for dimension or fact tables."""
    ws = wb.create_sheet(sheet_name)

    headers = ["Table", "Column", "Type", "Key", "Nullable", "Description (EN)", "Description (FR)", "Example"]
    ws.append(headers)
    for cell in ws[1]:
        apply_header_style(cell)

    tables = data.get(table_type, [])
    for table in tables:
        table_name = table.get('name', '')
        columns = table.get('columns', [])

        if not columns:
            continue

        for i, col in enumerate(columns):
            key_type = ""
            if col.get('is_key'):
                key_type = "PK"
            elif col.get('is_foreign_key'):
                key_type = "FK"
            elif col.get('calculated'):
                key_type = "Calc"

            row = [
                table_name if i == 0 else "",
                col.get('name', ''),
                col.get('data_type', ''),
                key_type,
                "Yes" if col.get('nullable', True) else "No",
                col.get('description', ''),
                col.get('description_fr', ''),
                col.get('example', '')
            ]
            ws.append(row)

            row_num = ws.max_row
            for j, cell in enumerate(ws[row_num], 1):
                apply_cell_style(cell, wrap=(j in [6, 7]))
                if i == 0 and j == 1:
                    cell.fill = TABLE_NAME_FILL
                    cell.font = Font(bold=True)

    set_column_widths(ws, [20, 28, 10, 6, 8, 45, 45, 25])

def create_relationships_sheet(wb, data):
    """Create the Relationships sheet."""
    ws = wb.create_sheet("Relationships")

    headers = ["Relationship", "From Table", "From Column", "To Table", "To Column", "Cardinality", "Cross Filter", "Notes"]
    ws.append(headers)
    for cell in ws[1]:
        apply_header_style(cell)

    relationships = data.get('relationships', [])
    for rel in relationships:
        row = [
            rel.get('name', ''),
            rel.get('from_table', ''),
            rel.get('from_column', ''),
            rel.get('to_table', ''),
            rel.get('to_column', ''),
            rel.get('cardinality', ''),
            rel.get('cross_filter', ''),
            rel.get('note', '')
        ]
        ws.append(row)
        for cell in ws[ws.max_row]:
            apply_cell_style(cell)

    set_column_widths(ws, [25, 20, 20, 20, 20, 15, 15, 40])

def create_measures_sheet(wb, data):
    """Create the Measures sheet."""
    ws = wb.create_sheet("Measures")

    headers = ["Category", "Measure Name", "Index", "Unit", "Description (EN)", "Description (FR)", "Formula Summary"]
    ws.append(headers)
    for cell in ws[1]:
        apply_header_style(cell)

    measures = data.get('measures', [])
    # Sort by category then index
    measures_sorted = sorted(measures, key=lambda x: (x.get('category', ''), x.get('index', 999)))

    current_category = None
    for measure in measures_sorted:
        category = measure.get('category', '')
        row = [
            category if category != current_category else "",
            measure.get('name', ''),
            measure.get('index', ''),
            measure.get('unit', ''),
            measure.get('description', ''),
            measure.get('description_fr', ''),
            measure.get('formula_summary', '')
        ]
        ws.append(row)

        row_num = ws.max_row
        for j, cell in enumerate(ws[row_num], 1):
            apply_cell_style(cell, wrap=(j in [5, 6, 7]))
            if category != current_category and j == 1:
                cell.fill = TABLE_NAME_FILL
                cell.font = Font(bold=True)

        current_category = category

    set_column_widths(ws, [18, 35, 8, 15, 40, 40, 50])

def create_key_identifiers_sheet(wb, data):
    """Create the Key Identifiers sheet."""
    ws = wb.create_sheet("Key Identifiers")

    headers = ["Identifier", "Format", "Example", "Description (EN)", "Description (FR)", "Used In Tables"]
    ws.append(headers)
    for cell in ws[1]:
        apply_header_style(cell)

    identifiers = data.get('key_identifiers', [])
    for ident in identifiers:
        row = [
            ident.get('name', ''),
            ident.get('format', ''),
            ident.get('example', ''),
            ident.get('description', ''),
            ident.get('description_fr', ''),
            ", ".join(ident.get('tables', []))
        ]
        ws.append(row)
        for cell in ws[ws.max_row]:
            apply_cell_style(cell, wrap=True)

    set_column_widths(ws, [25, 40, 30, 40, 40, 50])

def main():
    """Main function to generate Excel workbook."""
    print(f"Loading YAML from: {YAML_PATH}")
    data = load_yaml()

    wb = Workbook()

    print("Creating Overview sheet...")
    create_overview_sheet(wb, data)

    print("Creating Dimension Tables sheet...")
    create_tables_sheet(wb, data, 'dimension_tables', "Dimension Tables")

    print("Creating Fact Tables sheet...")
    create_tables_sheet(wb, data, 'fact_tables', "Fact Tables")

    print("Creating Relationships sheet...")
    create_relationships_sheet(wb, data)

    print("Creating Measures sheet...")
    create_measures_sheet(wb, data)

    print("Creating Key Identifiers sheet...")
    create_key_identifiers_sheet(wb, data)

    print(f"Saving to: {OUTPUT_PATH}")
    wb.save(OUTPUT_PATH)
    print("Done!")

if __name__ == "__main__":
    main()
