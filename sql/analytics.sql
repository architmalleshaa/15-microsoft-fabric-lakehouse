SELECT Country,
       COUNT(DISTINCT InvoiceNo) AS order_count,
       COUNT(DISTINCT CustomerID) AS customer_count,
       SUM(line_revenue) AS revenue
FROM retail_sales
GROUP BY Country;

SELECT CAST(InvoiceDate AS DATE) AS order_date,
       SUM(line_revenue) AS revenue,
       SUM(Quantity) AS units
FROM retail_sales
GROUP BY CAST(InvoiceDate AS DATE);
