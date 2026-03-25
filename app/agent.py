from groq import Groq
from tools import get_all_products, get_low_stock, check_stock
from vector_db import search_products

client = Groq()

def decide_tool(query):
    prompt = f"""
    You are an AI agent. Decide which function to call.

    Available tools:
    1. get_all_products
    2. get_low_stock
    3. check_stock
    4. search_products

    User query: "{query}"

    Respond ONLY with tool name.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",  # ✅ updated model
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()


def run_agent(user_query):
    tool = decide_tool(user_query)

    if "get_all_products" in tool:
        return get_all_products()

    elif "get_low_stock" in tool:
        return get_low_stock()

    elif "check_stock" in tool:
        return check_stock(user_query)

    else:
        return search_products(user_query)