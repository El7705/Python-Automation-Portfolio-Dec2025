motivation = "UNSTOPPABLE IN 2026!"
print("Goal:", motivation)

confidence_str = input("Current confidence level (1-100): ")
confidence_level = int(confidence_str)

new_level = confidence_level + 50
print(f"Goal confidence level: {new_level}")

remainder = 12 % 3
print(f"10 divided by 3 leaves a remainder of: {remainder}")

earning_target = 2000
current_earned = int(input("How much have you earned so far (₹)? "))
if current_earned >= earning_target:
    print(" Target ACHIEVED!")
elif current_earned > earning_target / 2:
   print("Over halfway there! Keep pushing!")
else:
    print("Focus. Execute the plan.")
   

print("\n--- 9-Times Table ---")
for i in range(1, 11):
  print(f"9 x {i} = {9 * i}")

  
count = 1
while count <= 5:
  print(f"Loop count: {count}")
  count += 1 # INCREMENT step


  # --- MINI SCRIPT: Line Counter (File Handling) ---

line_count = 0
file_name = 'data_input.txt'

try:
# 'r' mode opens the file for reading. The 'with' statement closes it automatically.
 with open(file_name, 'r') as file_handle:
        # The 'for line in file_handle' iterates once for every line in the file
        for line in file_handle:
            line_count += 1
    
        print(f"\n[MINI-SCRIPT RESULT]: The file '{file_name}' has {line_count} lines.")

except FileNotFoundError:
    print(f"\nERROR: Could not find '{file_name}'. Make sure it is in the same folder.")