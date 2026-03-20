import os
import argparse
import sys
from dotenv import load_dotenv

from google import genai
from google.genai import types

from call_function import *
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError('API key not found. You likely need a .env file with a GEMINI_API_KEY variable.')


parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose",action="store_true", help="Enable verbose output")

args = parser.parse_args()


client = genai.Client(api_key=api_key)

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
for _ in range(20):

    response = client.models.generate_content(model='gemini-2.5-flash',
                                            contents=messages,
                                            config=types.GenerateContentConfig(
                                                    tools=[available_functions], system_instruction=system_prompt,
                                                    ),
                                            )
    if response.candidates:
        for possible_response in response.candidates:
            messages.append(possible_response.content)
    
    
    if response.usage_metadata == None:
        raise RuntimeError('Response metadata empty.  API request likely failed.')
    if args.verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        print(f'User prompt: {args.user_prompt}')

    function_results = []
    if response.function_calls != None:
        for function_call in response.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")
            function_call_result = call_function(function_call)
            function_response = function_call_result.parts[0].function_response.response
            if function_call_result.parts[0].function_response == None:
                print("No function response")
                print(response.text)
                break
            elif function_response == None:
                print("No function used")
                print(response.text)
                break
            else:
                function_results.append(function_call_result.parts[0])

            if args.verbose:
                print(f"-> {function_response}")
            
        if function_results:
            messages.append(types.Content(role="user", parts=function_results))
                
    else:
        print("Response:")
        print(response.text)
        break

print("Agent loop exited without breaking.")
if not response.text:
    sys.exit("No response given...")
    
    



