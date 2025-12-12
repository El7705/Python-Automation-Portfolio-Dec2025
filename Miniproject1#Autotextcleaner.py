import re # This is needed for advanced text manipulation

# --- 1. Define the Core Cleaning Function ---
def clean_file_content(messy_text):
    """
    Cleans text by removing multiple spaces, tabs, and stripping surrounding whitespace.
    """
    # 1. Use re.sub to find and replace any sequence of 2 or more spaces/tabs with a single space.
    # The 'r' before the string means 'raw string'
    clean_once = re.sub(r'\s{2,}', ' ', messy_text)
    
    # 2. Remove leading/trailing whitespace (spaces, newlines) using strip()
    final_clean = clean_once.strip()
    
    return final_clean


# --- 2. File Handling: Input ---

# Create a sample messy file input string. You would normally read this from a file.
MESSY_INPUT_TEXT = """
    This   file   has   many   extra
spaces       and     newlines.
  We   need   it   to   be   clean.   
"""

# Call the function to clean the text
cleaned_output = clean_file_content(MESSY_INPUT_TEXT)

# --- 3. File Handling: Output ---

OUTPUT_FILENAME = "clean_report_output.txt"

# 'w' mode opens the file for writing (will overwrite content if the file exists)
try:
    with open(OUTPUT_FILENAME, 'w') as file:
        file.write(cleaned_output)
        
    print(f"\n[PROJECT 1 COMPLETE] Successfully cleaned text and saved to: {OUTPUT_FILENAME}")
    print(f"Original Length: {len(MESSY_INPUT_TEXT)}, Cleaned Length: {len(cleaned_output)}")
    
except Exception as e:
    print(f"An error occurred while saving the file: {e}")