import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_google_genai import ChatGoogleGenerativeAI

def main():
    # Load environment variables
    load_dotenv()
    if not os.environ.get("GOOGLE_API_KEY") and not os.environ.get("GEMINI_API_KEY"):
        parent_env = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
        if os.path.exists(parent_env):
            load_dotenv(parent_env)

    google_api_key = os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY")
    tavily_api_key = os.environ.get("TAVILY_API_KEY")
    
    if not google_api_key:
        print("Warning: GOOGLE_API_KEY or GEMINI_API_KEY is not set.")
    if not tavily_api_key:
        print("Warning: TAVILY_API_KEY is not set. Tavily search will fail.")
        
    print("Initializing LangChain Search Agent...")
    
    # 1. Define LLM
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        temperature=0,
        api_key=google_api_key
    )
    
    # 2. Define Tools
    search = TavilySearchResults(max_results=3)
    tools = [search]
    
    # 3. Create the Agent using LangChain v1.0+ create_agent API
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="You are a helpful assistant. Use the search tool to answer questions about current events."
    )
    
    # 4. Execute Query
    query = "What are the latest developments with SpaceX Starship as of June 2026?"
    print(f"\nRunning query: '{query}'\n")
    try:
        response = agent.invoke({"messages": [("user", query)]})
        print("\nAgent Response:")
        # The response is a state dictionary containing the list of messages
        if "messages" in response and response["messages"]:
            print(response["messages"][-1].content)
        else:
            print(response)
    except Exception as e:
        print(f"\nAn error occurred while running the agent: {e}")

if __name__ == "__main__":
    main()
