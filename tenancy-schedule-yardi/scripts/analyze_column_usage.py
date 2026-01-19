"""
Column Usage Analyzer for Power BI Semantic Model
Identifies columns that are not used in any calculation or DAX query.
"""

import re
from pathlib import Path
from collections import defaultdict

# Paths
SCRIPT_DIR = Path(__file__).parent
PROJECT_DIR = SCRIPT_DIR.parent
TABLES_DIR = PROJECT_DIR / "Tenancy Schedule.SemanticModel" / "definition" / "tables"
DAX_DIR = PROJECT_DIR / "Tenancy Schedule.SemanticModel" / "DAXQueries"

def extract_columns_from_tmdl(file_path):
    """Extract all columns from a TMDL file."""
    columns = []
    table_name = None

    content = file_path.read_text(encoding='utf-8')

    # Get table name
    table_match = re.search(r'^table\s+(.+)$', content, re.MULTILINE)
    if table_match:
        table_name = table_match.group(1).strip()

    # Find all column definitions
    # Pattern matches: column 'Column Name' or column ColumnName
    col_pattern = re.compile(r"^\s+column\s+'?([^'=\n]+)'?\s*(?:=|$)", re.MULTILINE)

    for match in col_pattern.finditer(content):
        col_name = match.group(1).strip()
        # Check if it's a calculated column (has = after column name)
        line = content[match.start():match.end()]
        is_calculated = '=' in line
        columns.append({
            'table': table_name,
            'column': col_name,
            'calculated': is_calculated
        })

    return table_name, columns

def search_column_usage(table_name, column_name, search_files):
    """Search for column usage patterns in all files."""
    usage_count = 0
    patterns = [
        f"{table_name}[{column_name}]",
        f"'{table_name}'[{column_name}]",
        f"[{column_name}]",  # Short reference
    ]

    for file_path in search_files:
        content = file_path.read_text(encoding='utf-8')
        for pattern in patterns:
            count = content.count(pattern)
            if count > 0:
                usage_count += count

    return usage_count

def main():
    print("=" * 80)
    print("COLUMN USAGE ANALYSIS - Tenancy Schedule Semantic Model")
    print("=" * 80)

    # Collect all TMDL files
    tmdl_files = list(TABLES_DIR.glob("*.tmdl"))
    dax_files = list(DAX_DIR.glob("*.dax")) if DAX_DIR.exists() else []

    all_search_files = tmdl_files + dax_files

    # Extract columns from all tables
    all_columns = []
    table_columns = defaultdict(list)

    for tmdl_file in tmdl_files:
        table_name, columns = extract_columns_from_tmdl(tmdl_file)
        for col in columns:
            all_columns.append(col)
            table_columns[table_name].append(col)

    print(f"\nTotal tables: {len(table_columns)}")
    print(f"Total columns: {len(all_columns)}")
    print(f"DAX query files: {len(dax_files)}")

    # Analyze usage for each column
    unused_columns = []
    low_usage_columns = []

    print("\n" + "=" * 80)
    print("ANALYZING COLUMN USAGE...")
    print("=" * 80)

    for col in all_columns:
        table = col['table']
        column = col['column']

        # Skip if column name is too generic
        if column in ['Index', 'Name', 'Category']:
            continue

        # Search for usage
        usage = 0
        for file_path in all_search_files:
            content = file_path.read_text(encoding='utf-8')
            # Skip the column definition itself
            if file_path.suffix == '.tmdl':
                # Count references in measures and calculated columns
                # Skip the actual column definition line
                lines = content.split('\n')
                for line in lines:
                    # Skip column definition lines
                    if f"column '{column}'" in line or f"column {column}" in line:
                        continue
                    if f"[{column}]" in line:
                        usage += 1
            else:
                # DAX files - count all references
                if f"[{column}]" in content:
                    usage += content.count(f"[{column}]")

        # Subtract 1 if it's a calculated column (self-reference)
        if col['calculated'] and usage > 0:
            usage = max(0, usage - 1)

        if usage == 0:
            unused_columns.append(col)
        elif usage <= 2:
            low_usage_columns.append({**col, 'usage': usage})

    # Output results
    print("\n" + "=" * 80)
    print("POTENTIALLY UNUSED COLUMNS")
    print("=" * 80)

    # Group by table
    unused_by_table = defaultdict(list)
    for col in unused_columns:
        unused_by_table[col['table']].append(col)

    for table, cols in sorted(unused_by_table.items()):
        print(f"\n{table}:")
        for col in cols:
            calc_marker = " [CALCULATED]" if col['calculated'] else ""
            print(f"  - {col['column']}{calc_marker}")

    print("\n" + "=" * 80)
    print("LOW USAGE COLUMNS (1-2 references)")
    print("=" * 80)

    low_usage_by_table = defaultdict(list)
    for col in low_usage_columns:
        low_usage_by_table[col['table']].append(col)

    for table, cols in sorted(low_usage_by_table.items()):
        print(f"\n{table}:")
        for col in cols:
            calc_marker = " [CALCULATED]" if col['calculated'] else ""
            print(f"  - {col['column']} (refs: {col['usage']}){calc_marker}")

    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"Total columns analyzed: {len(all_columns)}")
    print(f"Potentially unused: {len(unused_columns)}")
    print(f"Low usage (1-2 refs): {len(low_usage_columns)}")

    return unused_columns, low_usage_columns

if __name__ == "__main__":
    unused, low_usage = main()
