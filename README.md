### Instructions:
1. Get an API key for [Gemini](https://aistudio.google.com/prompts/new_chat) and define it as a string-type variable in a .env file named GEMINI_API_KEY.

2. Create a working directory for the project you would like to use the agent for.  By default it is set to the example directory in this repo which is "./calculator".

3. Change the WORKING_DIR variable in the config.py file to your desired directory.

Once you have done the above steps you should be able to call the agent by running the main.py file and adding your prompt as an argumewnt in the command line.  For example 'python main.py "When did the Boston tea party happen?"' or 'uv run main.py "fix ___ bug in my code" etc.  Note that you can also use a --verbose argument which will give token usage data and function call/response information. 
