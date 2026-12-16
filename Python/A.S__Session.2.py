"""Tasks
1.
<p>Create 'stationery_bill.py' for a fictional stationery shop whose name you invent. Start with a multiline comment holding your name and today's date, then define snake_case variables notebook_qty = 5, notebook_rate = 62, pen_box_qty = 2, pen_box_rate = 148, file_qty = 1 and file_rate = 165. Print each item's amount with a one-line comment above each print. Run it from the terminal; the amounts must be 310, 296 and 165.</p>
2.
<p>Extend 'stationery_bill.py' with variables subtotal, discount_rate = 0.05, discount_amount, gst_rate = 0.05 (charged on the discounted amount) and final_bill, and print each. Then re-assign notebook_rate to 64 and print final_bill again (about 769.07 before, about 779.05 after). Re-assign bill_status from 0 to 'PAID' to see dynamic typing. Constraint: Do not use type(), casting or f-strings yet.</p>
3.
<p>Create 'syntax_checks.ipynb' with three cells that fail on purpose: an IndentationError (a two-line cell where the second print line has four extra spaces), a NameError (the misspelled variable Notebook_qty) and a SyntaxError (a variable named class). Below each failing cell, add a corrected cell using your stationery bill values. Submit with the three error outputs visible. Hint: Run the failing cells one by one, because Run All stops at the first error.</p>"""


# (1)
notbook_qty = 5
notbook_rate = 62
pen_box_qty = 2
pen_box_rate = 148
file_qty = 1
file_rate = 165

print("notbook:",notbook_qty * notbook_rate)
print("pen_box:",pen_box_qty * pen_box_rate)
print("file:",file_qty * file_rate)

# (2)



# (3)
print("Stationery Bill")  # IndentationError
    print("Notebook:", 310)
# corrected 
print("Stationery Bill")
print("Notebook:", 310)


notebook_qty = 5  # NameError                                 
print(Notebook_qty)
#corrected
notebook_qty = 5
print(notebook_qty)


class = 100  # SyntaxError because class is a reserved keyword of python.so don't use for variable name
print(class)
#corrected
class_name = 100
print(class_name)
