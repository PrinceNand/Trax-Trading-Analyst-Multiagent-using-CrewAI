from crewai import Crew

from tasks.analyse_task import get_stock_analysis
from tasks.trade_task import trade_decision
from agents.analyst_agent import analyst_agent
from agents.trader_agent import trader_agent

stock_crew = Crew(
    agents=[analyst_agent, trader_agent],
    tasks=[get_stock_analysis, trade_decision],
    verbose=True
)

# Full flow of the code done is explained here - Prince Nand
# User Request
#       ↓
# Task 1: get_stock_analysis
#       ↓ (task uses → analyst_agent)
# analyst_agent
#       ↓ (agent calls → get_stock_price tool)
#  get_stock_price(stock_symbol)
#       ↓
#  Live Stock Data Returned
#       ↓
# analyst_agent produces analysis
#       ↓
# Output of Task 1 (Stock Analysis)
#       ↓
# Task 2: trade_decision
#       ↓ (task uses → trader_agent)
# trader_agent receives:
#      - User request
#      - Stock analysis result
#       ↓
# trader_agent thinks
#       ↓
# Makes a trade decision (Buy / Sell / Hold)
#       ↓
# Final Output to User
