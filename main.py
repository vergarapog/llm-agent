import os
import argparse
from dotenv import load_dotenv
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None:
    raise RuntimeError("API key not found")

from google import genai

client = genai.Client(api_key=api_key)

def main():
    print("Hello from bootdevaiagent!")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for i in range(20):
        response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
         )
        
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
    
        if response.usage_metadata == None:
            raise RuntimeError("Api usage_metadata not found")
        
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

        function_responses = []
        

        if response.function_calls:
            function_calls = response.function_calls

            for fc in function_calls:
                # print(f"Calling function: {fc.name}({fc.args})")
                function_call_result = call_function(fc, args.verbose)

                if not function_call_result.parts:
                    raise Exception("Empty parts in function call result")
                
                if not function_call_result.parts[0].function_response:
                    raise Exception("Missing function response in function call result")
                
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("Missing actual function result")
                
                function_responses.append(function_call_result.parts[0])

            print(f"-> {function_call_result.parts[0].function_response.response}")

        else:
            print(response.text)
            break

        messages.append(types.Content(role="user", parts=function_responses))

        if i == 20:
            raise Exception('Maximum number of iterations reached')




if __name__ == "__main__":
    main()
