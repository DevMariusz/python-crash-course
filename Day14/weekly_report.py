import csv
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

def main():
    #Default filename, override from command line if provided

    #*************************************************************************************************************
    #---allows command line to run file with inputs - python weekly_report.py sales_raw.csv weekly_report.xlsx
    #*************************************************************************************************************

    input_file = sys.argv[1] if len(sys.argv)>1 else "sales_raw.csv"
    output_file = sys.argv[2] if len(sys.argv)>2 else "weekly_report.xlsx"
    
    print(f"Reading from {input_file}")
    with open(input_file) as f:
        reader = csv.DictReader(f)
        rows = [row for row in reader]
    cleaned_rows, skipped = clean_rows(rows)
    print(f"Loaded {len(rows)} rows; kept {len(cleaned_rows)}, dropped {skipped}.")
    by_person = summarize_by_salesperson(cleaned_rows)
    by_category = summarize_by_category(cleaned_rows)
    performers = top_performers(cleaned_rows)
    write_report(cleaned_rows,by_person,by_category,performers,output_file)


def write_report(cleaned_rows, by_person, by_category,performers,filename):
    wb = Workbook()
    #---Sheet 1: Raw Data ---
    ws = wb.active
    ws.title = "Raw Data"
    headers = ['Date', 'Salesperson', 'Product', 'Category', 'Quantity', 'Revenue']
    ws.append(headers)
    for row in cleaned_rows:
        ws.append([
            row["date"],
            row["salesperson"],
            row["product"],
            row["category"],
            row["quantity"],
            row["revenue"]
        ])
    #---Sheet 2: By Salesperson ---
    ws2 = wb.create_sheet("By Salesperson")
    ws2.append(["Salesperson","Revenue","Deals"])
    for person, stats in sorted(by_person.items()):
        ws2.append([person,round(stats["revenue"],2),stats["deals"]])
    #---sheet 3: By Category ---
    ws3 = wb.create_sheet("By Category")
    ws3.append(["Category", "Revenue", "Units"])
    for category, stats in sorted(by_category.items()):
        ws3.append([category,round(stats["revenue"],2),stats["units"]])
    #---sheet 4: Top Performers ---
    ws4 = wb.create_sheet("Top Performers")
    ws4.append(["Metric","Value","Revenue"])
    ws4.append(["Top Salesperson",performers["top_person"],
                round(performers["top_person_revenue"],2)])
    ws4.append(["Top Product",performers["top_product"],
                round(performers["top_product_revenue"],2)])
    #---Apply formatting to every header row---
    header_font = Font(bold=True,color="FFFFFF")
    header_fill = PatternFill("solid",fgColor="2E5E8F")
    center = Alignment(horizontal="center")
    for sheet in wb.worksheets:
        for cell in sheet[1]:
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = center
        #Auto widen columns to fit content
        for column_cells in sheet.columns:
            max_length = max(len(str(cell.value or "")) for cell in column_cells)
            sheet.column_dimensions[column_cells[0].column_letter].width = max_length + 3
    wb.save(filename)
    print(f"\nReport written to {filename}")

def clean_rows(rows):
    '''Strip whitespace, drop incomplete rows, convert numeric fields.'''
    skipped = 0
    rows = strip_whitespace(rows)
    rows, skipped = drop_rows(rows)
    rows = convert_numeric(rows)

    print(f"Cleaned: {len(rows)} rows kept, {skipped} rows dropped.")
    return rows, skipped

def strip_whitespace(rows):
    '''Strip whitespace from all fields'''
    cleaned = []
    for row in rows:

        row = {k: v.strip() if isinstance(v,str) else v for k, v in row.items()}

        #----line above is same as:

        # new_row = {}  
        # for k, v in row.items():       
        #     if isinstance(v, str):           
        #         new_row[k] = v.strip()       
        #     else:           
        #         new_row[k] = v  
        # row = new_row

        cleaned.append(row)

    return cleaned

def drop_rows(rows):
    '''drop rows missing critical fields'''
    skipped = 0
    cleaned = []
    for row in rows:
        if not row["date"] or not row["salesperson"]:
            skipped +=1
            continue
        cleaned.append(row)

    return cleaned, skipped

def convert_numeric(rows):
    '''convert numeric fields'''
    cleaned = []
    for row in rows:
        row["quantity"] = int(row["quantity"])
        row["revenue"] = float(row["revenue"])
        cleaned.append(row)

    return cleaned

def summarize_by_salesperson(rows):
    '''Return a dict of salesperson > {'revenue':..., 'deals':... }.'''
    totals = {}
    for row in rows:
        person = row["salesperson"]
        if person not in totals:
            totals[person] = {"revenue":0.0,"deals":0}
        totals[person]["revenue"] += row["revenue"]
        totals[person]["deals"] += 1
    return totals

def summarize_by_category(rows):
    '''Return a dict of categories > {'revenue':..., 'qty':... }.'''
    totals = {}
    for row in rows:
        category = row["category"]
        if category not in totals:
            totals[category] = {"revenue":0.0,"units":0}
        totals[category]["revenue"] += row["revenue"]
        totals[category]["units"] += row["quantity"]
    return totals

def top_performers(rows):
    '''Returns the top sales person and top product by renvenue'''
    person_totals = {}
    product_totals = {}
    for row in rows:
        person = row["salesperson"]
        product = row["product"]
        # .get returns 0 if value is not if the list yet
        person_totals[person] = person_totals.get(person,0) + row["revenue"]
        product_totals[product] = product_totals.get(product,0) + row["revenue"]
    top_person = max(person_totals, key=person_totals.get)
    top_product = max(product_totals, key=product_totals.get)
    return {
        "top_person":top_person,
        "top_person_revenue":person_totals[top_person],
        "top_product":top_product,
        "top_product_revenue":product_totals[top_product],
    }





if __name__=="__main__":
    main()















# with open("sales_raw.csv") as f:
#     reader = csv.DictReader(f)
#     rows = [row for row in reader]

# ------check data coming in--------
# print(f"Loaded {len(rows)} rows.")
# print(f"First row: {rows[0]}")
# print(f"Last row: {rows[-1]}")
# print(f"Columns: {list(rows[0].keys())}")

# cleaned_rows = clean_rows(rows)

# by_person = summarize_by_salesperson(cleaned_rows)
# by_category = summarize_by_category(cleaned_rows)

# print("\nSales by person:")
# for person, stats in sorted(by_person.items()):
#     print(f" {person}:${stats['revenue']:,.2f} across {stats['deals']} deals")

# print("\nSales by category:")
# for category, stats in sorted(by_category.items()):
#     print(f" {category}:${stats['revenue']:,.2f} --- {stats['units']} units")

# print("\nTop Performers:")
# print(f"Sales person = {next(iter(dict(sorted(by_person.items(),key=lambda x: x[1]['revenue'],reverse=True))))}")#lamda sorts by revenue, next iter prints first item in dictionary
# print(f"Category = {next(iter(dict(sorted(by_category.items(),key=lambda x: x[1]['revenue'],reverse=True))))}")

# performers = top_performers(cleaned_rows)
# print(f"\nTop Sales Person: {performers['top_person']}  (${performers['top_person_revenue']:,.2f})")
# print(f"\nTop Product: {performers['top_product']}  (${performers['top_product_revenue']:,.2f})")

# write_report(cleaned_rows,by_person,by_category,performers,"weekly_report.xlsx")
