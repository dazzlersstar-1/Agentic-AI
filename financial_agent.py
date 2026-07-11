from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.duckduckgo import DuckDuckGo
from phi.tools.yfinance import YFinanceTools
from dotenv import load_dotenv # New import

# Load environment variables
load_dotenv()

# Initialize your Web Search Agent
websearch_agent = Agent(
    name="WebSearchAgent",
    role="You are a helpful assistant that can search the web for information.",
    model=Groq(id="llama-3.3-70b-versatile"), # Updated to a fast, reliable tool-use model
    tools=[DuckDuckGo()],
    instructions=["Always show sources for your answers. If you cannot find the answer, say 'I don't know'."],
    show_tool_calls=True, # Fixed: removed the extra 's'
    markdown=True,
)

financial_agent = Agent(
    name="FinancialAgent",
    role="You are a financial assistant that can provide stock market information and financial news.",
    model=Groq(id="llama-3.3-70b-versatile"), # Updated to a fast, reliable tool-use model
    tools=[YFinanceTools(stock_price=True, analyst_recommendations=True, company_info=True)],
    instructions=["Always show sources for your answers. If you cannot find the answer, say 'I don't know'.", "Use table to display financial data when appropriate."],
    show_tool_calls=True,
    markdown=True,
)

multi_agent = Agent(
    name="MultiAgent",
    role="You are a multi-agent system that can handle both web search and financial queries.",
    model=Groq(id="llama-3.3-70b-versatile"), # Updated to a fast, reliable tool-use model
    team=[websearch_agent, financial_agent],
    instructions=["Always show sources for your answers. If you cannot find the answer, say 'I don't know'."],
    show_tool_calls=True,
    markdown=True,
)
# Test your new agent directly in the terminal
multi_agent.print_response("what is the cuurent stock price of tesco")