import os
from openai import OpenAI

def main():
    try:
        # ⚠️ Replace this with your actual API key or use .env
        api_key = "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"

        if not api_key:
            raise ValueError("API key not found. Set your API key!")

        # Initialize OpenAI client
        client = OpenAI(api_key=api_key)

        # Get prompt from user
        user_input = input("Enter your prompt: ")

        # Create chat completion
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": user_input}]
        )

        # Print AI response
        print("\nAI Response:")
        print(response.choices[0].message['content'])

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()