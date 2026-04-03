def risk_agent(df):

    risks = []

    region_demand = df.groupby('region')['demand'].sum()
    if region_demand.max() / region_demand.sum() > 0.5:
        risks.append("High regional concentration risk.")

    monthly = df.groupby(['year','month'])['demand'].sum()
    if monthly.std() > monthly.mean() * 0.5:
        risks.append("Demand is highly volatile.")

    return risks