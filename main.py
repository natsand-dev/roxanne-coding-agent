import os
import argparse
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
def main():
    parser = argparse.ArgumentParser(description='Coding Agent')
    parser.add_argument('user_prompt', type=str, help='-- Takes a string and passes it through to the agent as a prompt')
    args = parser.parse_args()
    print("Hello from roxanne-coding-assist!")
    if api_key==None:
        raise RuntimeError('Unknown API Key')
    else:
        from google import genai
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(model='gemini-2.5-flash', contents=f'{args}')
        prompt = response.usage_metadata.prompt_token_count
        reply = response.usage_metadata.candidates_token_count
        if reply == None:
            raise RuntimeError('No response from Google, check Gemini status.')
        print(f'Prompt tokens: {prompt}')
        print(f'Response tokens: {reply}')
        print(response.text)

if __name__ == "__main__":
    main()
