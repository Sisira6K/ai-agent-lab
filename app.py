import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_core.tools import Tool
from datetime import datetime

# ----------------------
# Tool Definitions
# ----------------------
def calculator(expression: str) -> str:
    """
    Evaluates a mathematical expression provided as a string.
    WARNING: Uses eval for demo purposes only.
    """
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"

def get_current_time(input: str) -> str:
    """
    Returns the current date and time in 'YYYY-MM-DD HH:MM:SS' format.
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def reverse_string(input: str) -> str:
    """
    Reverses the given string.

    Args:
        input (str): The string to be reversed.

    Returns:
        str: The reversed string.
    """
    return input[::-1]

def weather_tool(input: str) -> str:
    """
    Returns weather information for a given date.

    Args:
        input (str): The date in the format "YYYY-MM-DD".

    Returns:
        str: Weather information for the given date.
             - "Sunny, 72°F" if the date matches today's date.
             - "Rainy, 55°F" for all other dates.

    Raises:
        ValueError: If the input date format is invalid.
    """
    try:
        # Parse the input date
        input_date = datetime.strptime(input, "%Y-%m-%d").strftime("%Y-%m-%d")
        today_date = datetime.now().strftime("%Y-%m-%d")

        # Return weather based on the date
        if input_date == today_date:
            return "Sunny, 72°F"
        else:
            return "Rainy, 55°F"
    except ValueError:
        raise ValueError("Invalid date format. Please use 'YYYY-MM-DD'.")


# ----------------------
# Main Function
# ----------------------
def main():
    load_dotenv()
    print("🚀 Starting Python LangChain Agent Demo...")

    # Load GitHub Token
    github_token = os.getenv("GITHUB_TOKEN")
    if not github_token:
        print("❌ GITHUB_TOKEN not found in environment variables.")
        print("💡 Create a .env file with: GITHUB_TOKEN=your_personal_access_token")
        return

    print("✅ GITHUB_TOKEN found. Proceeding...")

    # Initialize ChatOpenAI with GitHub model
    chat = ChatOpenAI(
        model="openai/gpt-4o",
        temperature=0,
        base_url="https://models.github.ai/inference",
        api_key=github_token
    )
    print("🤖 ChatOpenAI instance created successfully.")

    # Tools List
    tools = [
        Tool(
            name="Calculator",
            func=calculator,
            description="A tool to evaluate mathematical expressions. Use this tool whenever a mathematical calculation is required."
        ),
        Tool(
            name="get_current_time",
            func=get_current_time,
            description="A tool to fetch the current date and time. Use this tool whenever the current time is needed."
        ),
        Tool(
            name="get_weather",
            func=weather_tool,
            description="A tool to fetch weather information for a given date. Accepts a date parameter formatted as 'YYYY-MM-DD'."
        ),
        Tool(
            name="reverse_string",
            func=reverse_string,
            description="Reverses a string. Input should be a single string."
        )
    ]

    # Create a test query
    query = "Reverse the string 'Hello World'"
    print(f"📝 Sending query to agent: {query}")

    # Create Agent
    agent_executor = create_agent(
        model=chat,  # Pass the ChatOpenAI instance
        tools=tools,
        system_prompt="You are a helpful and professional AI assistant."
    )

    # ----------------------
    # Test Queries
    # ----------------------
    test_queries = [
        "What time is it right now?",
        "What is 25 * 4 + 10?",
        "Reverse the string 'Hello World'",
        "Weather today"
    ]

    print("\n📝 Running example queries:\n")

    for query in test_queries:
        print(f"📝 Query: {query}")
        print("─" * 50)
        try:
            result = agent_executor.invoke({
                "messages": [
                    {"role": "user", "content": query}
                ]
            })
            response = result["messages"][-1]  # AIMessage object
            print(f"✅ Result: {response.content}\n")
        except Exception as e:
            print(f"❌ Error: {str(e)}\n")

    # Define a test query that requires two function calls
    query = "What's the weather like today?"

    print("Running test query:\n")
    print(f"📝 Query: {query}")
    print("─" * 50)
    try:
        # Step 1: Call get_current_time to get today's date
        today_date = get_current_time("")
        print(f"✅ Current Date: {today_date}")

        # Step 2: Call get_weather with today's date
        weather_info = weather_tool(today_date.split(" ")[0])  # Extract only the date part
        print(f"✅ Weather Info: {weather_info}")

        # Combine both pieces of information
        result = f"Today's date is {today_date}, and the weather is {weather_info}."
        print(f"✅ Result: {result}\n")
    except Exception as e:
        print(f"❌ Error: {str(e)}\n")

    print("🎉 Agent demo complete!")

# ----------------------
if __name__ == "__main__":
    main()