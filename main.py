import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions, call_function

def main():
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not found in the environment variables")

    client = genai.Client(api_key=api_key)


    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    response = client.models.generate_content(
        model='gemma-4-31b-it', contents=messages, config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions])
    )
    if response.usage_metadata is not None:
        if args.verbose:
            print(f'User prompt: {args.user_prompt}')
            print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
            print(f'Response tokens: {response.usage_metadata.candidates_token_count}')
        if response.function_calls is not None:
            for function_call in response.function_calls:
                function_result = call_function(function_call, args.verbose)
                if function_result.parts is None: 
                    raise Exception(f'function_call.parts returned no result')
                if function_result.parts[0].function_response is None:
                    raise Exception(f'function_call.parts[0].function_response returned no result')
                if function_result.parts[0].function_response.response is None:
                    raise Exception(f'function_call.parts[0].function_response.response returned no result')
                messages.append(function_result.parts[0])
                if args.verbose:
                    print(f'-> {function_result.parts[0].function_response.response}')
        else:
            print(f'Response: {response.text}')
    else:
        raise RuntimeError("Usage metadata is not available")


if __name__ == "__main__":
    main()
