import os
import argparse
import sys
from config import *
from functions.call_function import available_functions, call_function
from prompts import SYSTEM_PROMPT
from dotenv import load_dotenv
from google import genai
from google.genai import types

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
        result_list = []    
        messages = [types.Content(role="user",parts=[types.Part(text=args.user_prompt)])]
        iteration_count = 1
        for i in range(ITERATION_LIMIT):
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(tools=[available_functions],system_instruction=SYSTEM_PROMPT))
            prompt_token_count = response.usage_metadata.prompt_token_count
            reply_token_count = response.usage_metadata.candidates_token_count
            iteration_count += 1

            if args.verbose == True:
                print(f'User prompt: {args.user_prompt}')
                print(f'Prompt tokens: {prompt_token_count}')
                print(f'Response tokens: {reply_token_count}')
            if reply_token_count == None:
                raise RuntimeError('No response from Google, check Gemini status.')

            for candidate in response.candidates:
                messages.append(candidate.content)

            function_calls = response.function_calls
            if function_calls != None:
                for function in function_calls:
                    print(f"Calling function: {function.name}({function.args})")
                    call_function_result = call_function(function)
                    if call_function_result.parts == None:
                        raise f'Error: call_function failed: No parts object returned'
                    if call_function_result.parts[0].function_response == None:
                        raise f'Error: call_function failed: No function_response object returned'
                    if call_function_result.parts[0].function_response.response == None:
                        raise f'Error: call_function failed: function_response.response was empty'
                    result_list.append(call_function_result.parts[0])
                    messages.append(types.Content(role="user",parts=result_list))

                    if args.verbose == True:
                        print(f'-> {call_function_result.parts[0].function_response.response}')
            else:
                response_text = response.text
                print(response_text)
                break
        
        if iteration_count > ITERATION_LIMIT:
            sys.exit(1)

if __name__ == "__main__":
    main()
