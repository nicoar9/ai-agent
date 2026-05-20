import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function

def main():
    
    load_dotenv()


    
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("no api key found!")

    print("Hello from ai-agent!")
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="enable verbose output")
   
    client = genai.Client(api_key=api_key)
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for _ in range(20):

        response = client.models.generate_content(
        model="gemini-2.5-pro", contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt, temperature=0),
        )
        if response.usage_metadata == None:
            raise RuntimeError("failed api request")
        
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        
        if response.candidates != None:
            for candidate in response.candidates:
                messages.append(candidate.content)
        if response.function_calls == None:
            print(response.text)
            return
            
        else:
            results = []
            for function_call in response.function_calls:
                function_call_result = call_function(function_call, args)
                if len(function_call_result.parts) == 0:
                    raise Exception("Function call failed")
                if function_call_result.parts[0].function_response == None:
                    raise Exception("Function call failed")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception("Function call failed")
                results.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=results))
            continue
            

                    
                


if __name__ == "__main__":
    main()
