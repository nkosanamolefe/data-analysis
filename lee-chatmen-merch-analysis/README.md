# **E-commerce Revenue Optimization: Analysing Merchandise Sales for a 7M+ TikTok Creator**

An end-to-end e-commerce data analytics project translating 7,394 transactional records from FY 2023/24 into an actionable growth strategy for TikTok creator Lee Chatmen's merchandise brand.

## **📌 Project Overview**

This project analyzes the sales performance, customer demographics, and purchasing behaviours of Lee Chatmen's merchandise store. By parsing raw transactional data, the analysis identifies high-value customer cohorts, uncovers operational bottlenecks, and models fan loyalty. The final outputs provide data-backed strategic recommendations to optimize international logistics, increase Average Order Value (AOV), and scale profitability.

### **Key Business Metrics Identified:**

* **7,394** Total Orders Processed  
* **$856,462** Total Revenue Generated  
* **74.4%** Revenue Concentration in Apparel (Clothing)  
* **8.31** Average Orders per Repeat Customer Proxy Group  
* **$961.30** Estimated Proxy Customer Lifetime Value (LTV)

## **🛠️ Data Architecture & Analytical Stack**

* **Source Data:** 7,394 order records containing transaction IDs, timestamps, product categories, pricing, locations, and customer demographics (Age, Gender).  
* **Tools Used:** Google Sheets & Excel  
* **Techniques Applied:**  
  * Data Cleaning & Parsing (removing nulls, standardizing product categories)  
  * Advanced Cohort Modelling (Demographic Proxy-ID grouping: Age \+ Gender \+ Location)  
  * Statistical Correlation (evaluating the relationship between product ratings and sales volumes)  
  * Pivot Tables & Dual-Axis Visualization

## **📈 Strategic Deep Dives & Insights**

### **1\. The Value-to-Volume Paradox (International Logistics Bottleneck)**

The data revealed a stark contrast between domestic and international purchasing behavior:

* **The Opportunity:** International customers are highly premium buyers, purchasing higher-tier items averaging **$101 per unit** compared to the domestic average of **$55 per unit**.  
* **The Friction:** High international shipping fees and cross-border logistical friction stifle volume. International orders accounted for only **3,813 total units**, whereas domestic demand reached **8,521 units**.  
* **The Insight:** High shipping costs act as a punitive tax on global loyalty, deterring high-value international fans from building larger basket sizes and purchasing in bulk.

### **2\. Modeling Customer Loyalty (Advanced Proxy-ID Cohorts)**

In the absence of primary Customer IDs, a custom demographic Proxy-ID grouping was generated to track returning behaviors:

* **Retention Metrics:** Repeat buyer behavior serves as the core revenue engine of the brand, accounting for **12,279 units sold** (via the proxy model) compared to only 55 units from one-time buyers.  
* **The LTV Proxy:** While repeat buyers spend slightly less per individual transaction ($115.68 vs. $150.06), they purchase significantly more over time, averaging **8.31 orders per proxy group**.  
* **Strategic Valuation:** This frequent returning behavior drives an estimated Proxy Lifetime Value (LTV) of **$961.30** ($115.68 ![][image1] 8.31), proving long-term retention dominates immediate basket sizes.

### **3\. Product Performance & Consumer Psychology**

* **Apparel Dominance:** Clothing is the undisputed primary revenue anchor, generating **74.40% of total sales** (6,097 units). While the creator's brand identity centers around miniature guitars, apparel serves as the core commercial engine.  
* **Ratings vs. Volume:** A scatter plot analysis of Average Rating vs. Total Volume Sold revealed a weak correlation coefficient of **0.19** (![][image2]). This mathematically proves that product reviews do not drive purchasing decisions—rather, buying behavior is fueled purely by brand affinity and creator loyalty.  
* **The Discount Leverage:** Orders with applied discounts contained an average of **2.9 items**, whereas full-price orders only contained **1.5 items**. Discounts are a highly verified lever to immediately lift basket depth.

## **🚀 Recommended Growth Roadmap**

Based on the quantitative analysis, the following strategic recommendations were presented to the management team:

1. **Establish International Fulfilment Hubs:** Partner with third-party logistics (3PL) providers in Europe/Asia to eliminate cross-border friction. Lowering international shipping costs will immediately unlock bulk-buying behaviour among high-spending ($101/unit) global fans.  
2. **Deploy Threshold-Based Discounting:** Capitalize on the correlation between discounts and bulk buying by implementing "Buy 2, Get 15% Off" or "Free Shipping Over $50" checkout logic to drive higher AOVs.  
3. **Expand High-Margin Collectibles:** Lean into the secondary market for Ornaments/Collectibles. Introduce scarcity-driven, "Limited Edition" miniature guitars tied to viral TikTok video milestones.  
4. **Develop a VIP Retention Loop:** Launch a loyalty program for returning customer cohorts, offering early access to high-margin apparel lines via exclusive email lists.  
5. **Liquidate Underperforming Inventory:** Discontinue and package slow-moving inventory (specifically Product ID BF1555) into promotional bundles to free up capital and warehouse capacity for top-performing apparel lines.

## **📂 Repository Contents**

* Final Business Report.pdf \- The polished, executive-ready presentation report for the management team.  
* images/ \- High-resolution data visualizations detailing demographics, product performance, shipping trends, and correlation analyses.  
* analysis\_sheets/ \- Reference sheets for formulas used, including Proxy-ID generation and correlation metrics.

*Note: This analysis was conducted using aggregated demographic proxies to model retention behaviour. True retention metrics may vary upon implementation of direct customer tracking systems.*

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABAAAAAZCAYAAAA4/K6pAAAArUlEQVR4XmNgGAXDCYiLi3OLiYmJo4sjAUZZWVkpIM2MLgEGEhISonJycquAikzQ5RggmhOAeDKQzYouCQfS0tIyQEN2yMjImCEJE6cZBtAMIU0zDMAMkZeXn0KyZigA2VwENOQ10BArdElCgBGoKQdks5SUlByQvR4tTPACuGYGqLMVFBQkiDUE5OwsoLMnMKD5mShDgBq1gAY0MeAIMKBmIaCaLhCNLjcKRgEA4mMgZRR3rW0AAAAASUVORK5CYII=>

[image2]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAGIAAAAaCAYAAABM1ImiAAAE50lEQVR4Xu2YWYhdRRCG72VyQYnbjLMvfcbBhQE3cENRQUhckKgYBbc8BcyLD2IwwQWMhBDcHhzFaPQlggtB8MkXDRiMBGMEFRIjaBAlGBxRXxLBiMv331M91j2ce+69ceY6yPmh6O7q6jrVVb1Un0qlxP8CPUmSrAwhbJ2YmHi4r6/vlKxAiS6AAKyBrqykAXmU+odjY2OnZ+VKLCAGBgZOwvk7oVfUJghT0Pfj4+M3ZGVLdAhW8zU49jD0l6NZ6BhO/gPao6MI0R7J4/TzRkZGEtXhTysQ0LIGpV3E6OjoOXz/SR2V2HMX9p2YlcmD5CSvcRovPVkZUEXuMvpnkH2B8vahoaGlXmB4eHhSevDjOM2eycnJE6hfgOy9qnvZtqBVzuDf7diJ6JFCC8g62lXXpx2xHnpXO8XzuwUtEOgLJn6hbODO2og97/X29p6alfVQv+Qkr3EaLz224CKWIPMsvE1yMjiL9gfQvrgQBfqvgH5L3EJG5ijljU5Xe+jv7z+Zwbugg4ODg0O+D4Uj0LfZPgy7FP7rlH1evltgBU9g01fYcHfk0e6F9sK7z8tmYQtor+QjT3qgA3GOSbrbfwpuoZmMHD3jdF2UpEH8EvqM9uPyWezvCO6jb9Fc4vtYNZfA/xXaz+T7xdMKor1Z21SBoBz0Y7oBOQUbjsoRjl2F/xq0s9kulfMtCNs83+Z5hPImtXVUoecH6POYjFC/VYFI7I4U9H3GPBfb/wr6uEV6TbYP3gb7+Fq1tS1DeqYGRZ76Kk0iO26hwXdncgIh/jbsOkw55fkRbtE1BEJ6pI/+TZHHGX+aC6iC/DwyfyogUWZeA2GTyt4PNT64WkZTPqi2Lh/qb1tg6kT/Ibuougo5slkg8vgR0eGSa4dvqOLs6+j7mTk/TbsWOzROPqF8Ffoa+g56rN2kYQ4uJT0G7bb6AXPylvl4IzCJO83AdukTJnJmVk9EtDnkODy0DsQKm1tbgaC9TDYxZpbypXg8u36N2xPtlb9ofwxtrbiAtUSSfz9UaT8U0mxpuZdfDNDdhF07zHEdBUJvnk4C4aAMcjNjfwmN6Xotm9Lqj0OSZlKXe34h4v1A+YDnR8MSdzEtJjRzeDN+RDOHN+N7uMRlX1GCQv/6PJ8WIuTfD3OpWuIur+OF3S1Kg9siSyELt7XsynO4HBkK7i36ppL0Ms8NhFaz2uyc8+UblVHG7FMqX/+uHUPKwBoCEywQKiOvEEXvBxnRkbICWKZ1W7uEM25u9T7RTg7p0Tl3TFjA3xG5V23NHmD1wLo70cvU74Ik/ZtQ10ep7KvhCAv/7BolMNMuMA2BsKNJO6KeCrcEgucm6ZmXfT/oVbndB4L6I37S/zXcpbgh8nRh0j7EvO6IPOx+xuYxJ0f9npBewGcYS1nRRtofxVe55g39iM7r/TjTtaWS+kt+elG/QaKMvdr1At/R6oWvAFylSEqpo1kfwST91a0Vtx1aBb3ccUq2wMDei7HzG2xbF9LdpGPiiUpjenl/kmaEK93QmpwJ73103KIg0N6vh2oUkBPpf0MOpVwNraV+BHrTO9h2+y50PGVyn0K7mx2NxwUdV3xkBbR8sQUhQhkLTrhWDtVvj2x/Aao462wFkLFXV/LvpKp+6lmwivTXpEO6CMJ0xX6QlihRokSJEiVKlChRosR842+VIa4cSzPXQgAAAABJRU5ErkJggg==>