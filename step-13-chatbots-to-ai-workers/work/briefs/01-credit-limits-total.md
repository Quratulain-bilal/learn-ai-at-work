# Brief 01 — A question: total of all customers' credit limits

**Prompt used (modified — see NOTES):** From `copperleaf/customers.csv`, what is the total of all customers' credit limits? Show the sum. (Changed: named the file path explicitly after an earlier vague "customer list" was ambiguous.)

## Result

**198,500**

Worked sum of `credit_limit` for all 30 customers in `copperleaf/customers.csv`.

| Check | Value |
| --- | --- |
| Rows in customers.csv | 30 |
| Sum of credit_limit | **198,500.00** |

## Check prompt response (abridged)

- Used only `customers.csv`? **Yes**  
- Source of figure: column `credit_limit`, every row  
- Guess? **No** — arithmetic  
- Changed other files? **No**

## My independent check

Re-added the column in a spreadsheet filter → **198,500**. **Matches key.**
