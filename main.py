import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_functions import *

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()


def main():
    if api_key == None:
        raise RuntimeError("No API Key Found")
    client = genai.Client(api_key=api_key)   

    given_prompt = args.user_prompt
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    for _ in range(20):
        

        GenerateContentResponse = client.models.generate_content(model="gemini-2.0-flash", config=types.GenerateContentConfig(system_instruction=system_prompt, temperature=0, tools=[available_functions]), contents=messages)
        if GenerateContentResponse.usage_metadata == None:
            RuntimeError("Prompt Not Accepted")

        candidates = GenerateContentResponse.candidates

        for candidate in candidates:
            messages.append(candidate.content)

        FunctionCall = GenerateContentResponse.function_calls
        prompt_tokens = GenerateContentResponse.usage_metadata.prompt_token_count
        response_tokens = GenerateContentResponse.usage_metadata.candidates_token_count


        if args.verbose:
            print(f"User prompt: {given_prompt}")
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Response tokens: {response_tokens}")
        if FunctionCall:
            function_results = []
            for function_call in FunctionCall:
                function_call_result = call_function(function_call, args.verbose)
                if function_call_result.parts == []:
                    raise Exception("placeholder")
                if function_call_result.parts[0].function_response == None:
                    raise Exception("placeholder2")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception("placeholder3")
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response['result']}")
                function_results.append(function_call_result.parts[0])
        else:
            print(f"Response: {GenerateContentResponse.text}")
            return
        
        messages.append(types.Content(role="user", parts=function_results))
        if _ == 19:
            print("Max Iterations Reached")
            exit(1)
    
    





if __name__ == "__main__":
    main()
