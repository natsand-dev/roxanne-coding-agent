import os
import argparse
from prompts import *
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
def main():
    parser = argparse.ArgumentParser(description='Coding Agent')
    parser.add_argument('user_prompt', type=str, help='-- Takes a string and passes it through to the agent as a prompt')
    parser.add_argument('--verbose', action='store_true', help='-- using this flag will enable verbose output into the console')
    args = parser.parse_args()

    print("Hello from roxanne-coding-assist!")
    if api_key==None:
        raise RuntimeError('Unknown API Key')
    else:
        from google import genai
        from google.genai import types

        messages = [types.Content(role="user",parts=[types.Part(text=args.user_prompt)])]
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT))
        prompt_token_count = response.usage_metadata.prompt_token_count
        reply_token_count = response.usage_metadata.candidates_token_count

        if args.verbose == True:
            print(f'User prompt: {args.user_prompt}')
            print(f'Prompt tokens: {prompt_token_count}')
            print(f'Response tokens: {reply_token_count}')
        if reply_token_count == None:
            raise RuntimeError('No response from Google, check Gemini status.')

        print(response.text)

if __name__ == "__main__":
    main()
