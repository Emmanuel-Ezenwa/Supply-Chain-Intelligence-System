def demand_analyst_agent(df):

    insights = []

    top_region = df.groupby('region')['demand'].sum().idxmax()
    insights.append(f"Highest demand is in the {top_region} region.")

    top_category = df.groupby('category')['demand'].sum().idxmax()
    insights.append(f"The most demanded category is {top_category}.")

    monthly = df.groupby(['year','month'])['demand'].sum()

    if monthly.iloc[-1] > monthly.iloc[0]:
        insights.append("Demand is generally increasing over time.")
    else:
        insights.append("Demand shows fluctuations over time.")

    return insights