# AI Supply Chain Intelligence System
_What should we stock, where, and in what quantity?_

This system is proposed to guide, direct, and provide a rule for inventory management, specifically for items in high demand and high supply. 

The need for this system cannot be undermined, as it is known that being on track with what is needed and in high demand increases the profit margin in a business.

# System Architecture

## ⚙️ Features

This system is designed as a multi-agent AI-powered decision support system for supply chain intelligence.

### 🔍 Demand Analyst Agent
- Identifies high-demand regions and product categories
- Analyses demand trends over time
- Generates automated insights from data

### Strategy Agent
- Recommends inventory allocation strategies
- Identifies high-priority product categories
- Suggests expansion opportunities based on demand

### Risk Agent
- Detects demand volatility and instability
- Identifies overdependence on regions or categories
- Flags potential overstock or low-demand risks

### Judge Agent (Decision Engine)
- Combines outputs from all agents
- Evaluates trade-offs between strategy and risk
- Produces a final business recommendation

### Hybrid Intelligence System
- Combines data analysis, rule-based logic, and system design
- Transforms raw data into actionable business decisions

## 📊 Dataset

This project uses the Superstore Sales Dataset, a real-world retail dataset commonly used for supply chain and business analytics.

### Dataset Description:
The dataset contains transactional sales data across multiple regions, product categories, and time periods. It is suitable for demand analysis, inventory planning, and business decision-making.

### Key Columns:
- Order Date → Date of customer order
- Ship Date → Shipping date
- Region → Geographic sales region
- Category → Product category (e.g., Furniture, Technology, Office Supplies)
- Sales → Revenue generated from each transaction
- Customer Segment → Type of customer
- Ship Mode → Delivery method

### Data Processing:
- Dates converted to datetime format
- Time-based features extracted (year, month, day)
- Sales used as a proxy for demand due to the absence of quantity data

### Source:
Superstore Dataset (Kaggle)

This project demonstrates how data science can evolve into intelligent systems that support real-world business decision-making.
