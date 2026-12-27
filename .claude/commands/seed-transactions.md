---
description: Seed random expense transactions for a user
allowed-tools: Read, Bash(python3:*), Bash(sqlite3:*)
---

Read `database/db.py` to understand the `expenses` table schema, 
categories list, and the `get_db()` helper.

Then ask the user for three inputs (wait for answers before proceeding):

1. **Which user?** — Show all users from the database (id, name, email) 
   and ask the user to pick one by id or email.

2. **How many transactions?** — Ask how many expense records to create.

3. **Date range?** — Ask for the date range in one of these formats:
   - A month name (e.g. "December 2026")
   - A specific range (e.g. "2026-12-01 to 2026-12-31")

After collecting all three inputs, write and run a Python script 
using Bash that:

- Generates the requested number of random expenses for the 
  selected user, distributed randomly across the given date range.
- Each expense has:
  - **category**: randomly picked from the app's category list 
    (Food, Transport, Bills, Health, Entertainment, Shopping, Other)
  - **amount**: realistic random amount in INR (₹20–₹5000 range)
  - **description**: a short realistic description matching the 
    category (e.g. "Chai and samosa" for Food, "Auto rickshaw" 
    for Transport, "Netflix subscription" for Entertainment)
  - **date**: randomly distributed within the given date range
- Uses `get_db()` pattern and parameterized queries from `db.py`.
- Prints summary: total inserted, user name, date range, and 
  a few sample entries.
