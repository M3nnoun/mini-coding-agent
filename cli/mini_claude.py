import argparse
from lib.llm import get_response_usage,get_final_awnser,agent_loop
from call_function import available_functions

def main():
    parser = argparse.ArgumentParser(description="Run a command.")
    parser.add_argument("user_prompt", help="Ask the agent to do somthing")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()
    if args.user_prompt:
        if args.verbose:
            # get_response_usage(args.user_prompt,available_functions)
            print(agent_loop(args.user_prompt,available_functions,args.verbose))
        else:
            print(agent_loop(args.user_prompt,available_functions))


if __name__=="__main__":
    main()