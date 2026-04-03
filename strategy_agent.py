def strategy_agent(df):

    decisions = []

    top_region = df.groupby('region')['demand'].sum().idxmax()
    decisions.append(f"Increase inventory in {top_region} region.")

    top_category = df.groupby('category')['demand'].sum().idxmax()
    decisions.append(f"Prioritize {top_category} products.")

    top_revenue_category = df.groupby('category')['revenue'].sum().idxmax()
    decisions.append(f"Focus on {top_revenue_category} for revenue growth.")

    return decisions