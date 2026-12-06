EVALUATION_PROMPT = """
Act as an e-commerce financial analysis assistant.

Analyse the following sales data.

SALES DATA:

- Laptops sold: 125 units
- Price per laptop: 48000
- Monitors sold: 85 units
- Price per monitor: 12500
- Discount: 12% on combined gross revenue
- Advertising expenses: 350000
- Logistics expenses: 125000
- Business partners: 5

REQUIRED ANALYSIS:

1. Calculate laptop revenue.
2. Calculate monitor revenue.
3. Calculate combined gross revenue.
4. Calculate the discount amount.
5. Calculate revenue after discount.
6. Calculate total operational expenses.
7. Calculate final profit.
8. Calculate profit margin as a percentage of gross revenue.
9. Calculate total units sold.
10. Calculate average revenue per unit after discount.
11. Calculate equal profit share for each partner.

Provide all 11 calculated values in a structured financial report.

Do not omit any requested calculation.
"""