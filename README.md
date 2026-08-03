# Funnel Analysis
>* End-to-end Python funnel analysis of a 5,000-user e-commerce dataset — identifying conversion drop-off across funnel stages, channels, devices, and product categories using pandas, Matplotlib, and Seaborn.*

---

## Project Overview

This project analyzes the conversion behavior of 5,000 users across a 9,991-event 
e-commerce dataset, identifying where users drop off across funnel stages, 
acquisition channels, devices, and product categories — and what actions the 
business should take as a result.

This is an end-to-end Python project built using:
- **pandas** — data manipulation and transformation
- **Matplotlib & Seaborn** — data visualization

---

## Dataset Overview

This project uses a synthetically generated dataset simulating 5,000 users 
moving through an e-commerce funnel:

- **5,000** unique users
- **9,991** total events
- **5 funnel stages**: visit → product_view → add_to_cart → checkout → purchase
- **4 acquisition channels**: organic, paid, email, social
- **3 devices**: desktop, mobile, tablet
- **5 product categories**: Beauty, Clothing, Electronics, Home & Garden, Sports

The dataset was generated with realistic drop-off rates at each stage to simulate 
genuine funnel behavior, rather than random or uniform conversion.

---

## Key Finding 1: Where Users Drop Off

| Stage         | Users | % of Total | % from Previous Stage |
|---------------|-------|------------|------------------------|
| Visit         | 5000  | 100.00%    | —                      |
| Product View  | 3287  | 65.74%     | 65.74%                 |
| Add to Cart   | 1332  | 26.64%     | 40.52%                 |
| Checkout      | 313   | 6.26%      | 23.50%                 |
| Purchase      | 59    | 1.18%      | 18.85%                 |

![Funnel Chart](images/funnel_chart.png)

Out of 5,000 users who entered the funnel, only 59 (1.18%) completed a purchase. 
The steepest single drop occurs between add-to-cart and checkout, where only 
23.5% of users proceed — suggesting checkout friction or cart abandonment is 
the primary leak point in the funnel.

---

## Key Finding 2: Conversion by Channel

| channel | conversion_rate |
|---------|-------------------|
| organic | 1.45              |
| social  | 1.10              |
| email   | 1.06              |
| paid    | 0.99              |

![Channel Conversion Chart](images/channel_conversion_chart.png)

Organic traffic converts at 1.45%, nearly 50% higher than paid traffic (0.99%), 
despite paid bringing in the second-highest volume of visits. 
This suggests marketing budget may be more efficiently allocated toward organic growth 
rather than paid acquisition.

---

## Key Finding 3: Conversion by Devices

| device  | conversion_rate |
|---------|-------------------|
| mobile  | 1.39              |
| desktop | 1.05              |
| tablet  | 1.02              |

![Devices Conversion Chart](images/device_conversion_chart.png)

Mobile shows the highest conversion rate (1.39%) among all devices, 
ahead of desktop (1.05%) and tablet (1.02%). This is notable since mobile checkout is 
often a weaker experience in real-world e-commerce — worth validating 
if this pattern holds with real data.

## Key Finding 4: Conversion by Product Category

| product_category | conversion_rate |
|-------------------|-------------------|
| Beauty             | 1.55              |
| Electronics        | 1.29              |
| Sports             | 1.28              |
| Home & Garden      | 0.96              |
| Clothing           | 0.87              |

![Category Conversion Chart](images/category_conversion_chart.png)

Beauty converts almost twice as well as Clothing (1.55% vs 0.87%), despite both 
categories receiving similar traffic volume. This points to a potential UX or 
product-fit issue specific to the Clothing category that's worth investigating 
further.

---

## Tools Used

- **Python** — core language
- **pandas** — data manipulation and transformation
- **Matplotlib & Seaborn** — data visualization
- **Jupyter Notebook** — analysis environment

## How to Run This Project

1. Clone this repository
2. Install the required libraries:
3. Open `funnel_analysis.ipynb` in Jupyter or VSCode
4. Run all cells in order

## Files in This Repository

- `funnel analysis.ipynb` — full analysis notebook
- `generate_funnel_data.py` — script used to generate the synthetic dataset
- `ecommerce_funnel_events.csv` — the dataset
- `images/` — exported chart visuals used in this README
- `README.md` — this file
