from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# Load environment variables from .env (for OPENAI_API_KEY)
load_dotenv()

def main():
    # Initialize the OpenAI model
    model = ChatOpenAI(temperature=0)
    
    print("Welcome! I'm your AI assistant. Type 'quit' to exit.")
    print("You can ask me to perform calculations or just chat with me.")
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() == "quit":
            print("Goodbye!")
            break
        
        # Stream the model's response
        print("\nAssistant: ", end="")
        for chunk in model.stream([HumanMessage(content=user_input)]):
            print(chunk.content, end="")
        print()  # newline after each answer

if __name__ == "__main__":
    main()