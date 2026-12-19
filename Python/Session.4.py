# Tasks
"""1.
<p>Decode four SKU codes written as variables in 'kirana_names.ipynb': 'KIR-2026-0042-AMD', 'KIR-2025-0107-SRT', 'KIR-2026-0003-BRD' and 'KIR-2024-0999-RJK'. Use only indexing and slicing, including a negative index, to print the year as int, the serial as int (0042 becomes 42), the branch code, and the whole code reversed with [::-1]. Constraint: Slice by position; do not use split().</p>
2.
<p>Finish 'kirana_names.ipynb' by printing a three-line receipt using f-strings and one `format()` call: item name left-aligned in 18 characters, quantity zero-padded to 3 digits, and amount right-aligned in 9 characters with 2 decimals. Use rice 5 kg at 62.5, dal 3 kg at 148 and oil 2 L at 165.25, so the amounts read 312.50, 444.00 and 330.50. Run Restart & Run All and submit.</p>
3.
<p>Create 'kirana_names.ipynb' with six messy product names in variables: ' sagar-TOOR dal 1kg ', 'MEHTA-oil 1L', ' patel-ATTA 5kg', 'jay-SUGAR 1kg ', ' om-POHA 500g' and 'laxmi-RICE 5kg'. Print a clean shelf label for each using strip(), replace('-', ' '), split() with ' '.join() to collapse double spaces, and capitalize(). 'MEHTA-oil 1L' must become 'Mehta oil 1l'. Constraint: Do not use loops; clean each name on its own line.</p>"""

#(1)
sku1 = "KIR-2026-0042-AMD"
sku2 = "KIR-2025-0107-SRT"
sku3 = "KIR-2026-0003-BRD"
sku4 = "KIR-2024-0999-RJK"

print("sku=1")
print("Year:", int(sku1[4:8]))
print("Serial:", int(sku1[9:13]))
print("Branch:", sku1[-3:])
print("Reverse:", sku1[::-1])

print("\nsku=2")
print("Year:", int(sku2[4:8]))
print("Serial:", int(sku2[9:13]))
print("Branch:", sku2[-3:])
print("Reverse:", sku2[::-1])

print("\nsku=3")
print("Year:", int(sku3[4:8]))
print("Serial:", int(sku3[9:13]))
print("Branch:", sku3[-3:])
print("Reverse:", sku3[::-1])

print("\nsku=4")
print("Year:", int(sku4[4:8]))
print("Serial:", int(sku4[9:13]))
print("Branch:", sku4[-3:])
print("Reverse:", sku4[::-1])

#(2)








