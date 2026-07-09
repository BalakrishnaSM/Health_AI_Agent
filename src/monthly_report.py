from portfolio_analyzer import PortfolioAnalyzer
from portfolio_llm import PortfolioLLM
from ppt_generator import PPTGenerator
import json

analyzer = PortfolioAnalyzer("../outputs/weekly_reports")

portfolio = analyzer.portfolio_metrics()

llm = PortfolioLLM()

monthly_summary = llm.generate(portfolio)


monthly_summary = (
    monthly_summary
    .replace("```json", "")
    .replace("```", "")
    .strip()
)



summary = json.loads(monthly_summary)

ppt = PPTGenerator()

ppt.generate(summary)