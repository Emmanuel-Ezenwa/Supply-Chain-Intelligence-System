from src.demand_agent import demand_analyst_agent
from src.strategy_agent import strategy_agent
from src.risk_agent import risk_agent


def judge_agent(df):

    demand = demand_analyst_agent(df)
    strategy = strategy_agent(df)
    risks = risk_agent(df)

    report = []

    report.append("FINAL BUSINESS RECOMMENDATION\n")

    report.append("Strategy:")
    report.extend(strategy)

    report.append("\nRisks:")
    report.extend(risks)

    if any("volatile" in r.lower() for r in risks):
        report.append("\nConclusion: Proceed cautiously.")
    else:
        report.append("\nConclusion: Safe to expand.")

    return "\n".join(report)
    