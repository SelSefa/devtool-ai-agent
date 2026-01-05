from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
from src.devtool.tools.repo_stats import (repo_file_stats, is_valid_json, is_valid_regex, count_lines, count_words, 
                                          extract_emails, normalize_whitespace, dedent_text, extract_urls, json_pretty)


load_dotenv()

def main():
    model = ChatOpenAI(temperature=0)
    
    tools = [repo_file_stats, is_valid_json, is_valid_regex, count_lines, count_words, 
             extract_emails, normalize_whitespace, dedent_text, extract_urls, json_pretty]
    agent_executor = create_react_agent(model, tools)

    print("Welcome, I'm your AI assistant. How can I help you today? Type 'quit' to end the conversation.")
    print("You can ask me to chat with me.")

    while True:
        user_input = input("\nYou: ").strip()
    
        if user_input == "quit":
            break
    
        print("\nAssistant: ", end="")
        for chunk in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]}
        ):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                    print(message.content, end="")
        print()
 
if __name__ == "__main__":
    main()