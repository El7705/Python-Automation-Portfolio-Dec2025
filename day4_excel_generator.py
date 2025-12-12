from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# --- 1. Load the existing Excel file (created by Pandas in Day 3) ---
# NOTE: Make sure Final_Marks_Report.xlsx exists in your folder!
try:
    workbook = load_workbook('Final_Marks_Report.xlsx')
    sheet = workbook.active # Get the active worksheet
    print("Excel workbook loaded for formatting.")
except FileNotFoundError:
    print("ERROR: Please run Mini Project #2 first to create Final_Marks_Report.xlsx")
    exit()


# --- 2. Define Styles (For Professional Look) ---

# Define a style for the headers (Bold text, blue background)
HEADER_FONT = Font(name='Arial', bold=True, color='FFFFFF') # White text
HEADER_FILL = PatternFill(start_color='004C99', end_color='004C99', fill_type='solid') # Dark Blue

# Define a style for passing marks (Green background)
PASS_FILL = PatternFill(start_color='CCFFCC', end_color='CCFFCC', fill_type='solid') # Light Green

# Center alignment
CENTER_ALIGN = Alignment(horizontal='center')


# --- 3. Apply Formatting to Headers ---
# Loop through the first row (the headers: ID, Name, Branch, Marks, Attendance)
for col_idx in range(1, sheet.max_column + 1):
    cell = sheet.cell(row=1, column=col_idx)
    
    # 3a. Apply the custom header style
    cell.font = HEADER_FONT
    cell.fill = HEADER_FILL
    
    # 3b. Center the alignment
    cell.alignment = CENTER_ALIGN
    
    # 3c. Adjust column width based on content (Optional, but professional)
    col_letter = get_column_letter(col_idx)
    sheet.column_dimensions[col_letter].width = 15


# --- 4. Apply Conditional Formatting (Marking the Passes) ---
# Loop through all rows starting from the second row (data rows)
for row_idx in range(2, sheet.max_row + 1):
    # Get the cell object for the Marks column (column D, index 4)
    marks_cell = sheet.cell(row=row_idx, column=4) 
    
    # Check if the mark is 80 or above (Highlighting 'A' grades)
    if marks_cell.value >= 80:
        # Apply the green fill style
        marks_cell.fill = PASS_FILL
        
    # Center all cells in the row for a tidy look
    for col_idx in range(1, sheet.max_column + 1):
        sheet.cell(row=row_idx, column=col_idx).alignment = CENTER_ALIGN


# --- 5. Save the Formatted Report ---
OUTPUT_FORMATTED = "Final_Formatted_Report.xlsx"
workbook.save(OUTPUT_FORMATTED)

print(f"\n[PROJECT 3 COMPLETE] Fully formatted Excel report saved as: {OUTPUT_FORMATTED}")