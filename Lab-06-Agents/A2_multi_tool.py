import subprocess
import time
import pygetwindow as gw
import os
import operator
import platform
import fnmatch
from datetime import datetime
import psutil
import re
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
import pyperclip
import pyautogui

llm= ChatOllama(model="llama3.2:3b", temperature=0)
print("Llama 3.2 model initialized!")


@tool
def calculator(expression: str) -> str:
    "Calculator operating.."

    # Validate expression
    if not re.fullmatch(r"[0-9+\-*/().% ]+", expression):
        return "Invalid mathematical expression"

    try:
        print("Opening Calculator...")
        subprocess.Popen("calc.exe")
        time.sleep(3)

        print("Finding Calculator window...")
        windows = gw.getWindowsWithTitle("Calculator")

        if not windows:
            return "Calculator window not found"

        print("Activating Calculator...")
        windows[0].restore()
        windows[0].activate()
        time.sleep(1)

        print("Entering expression:", expression)

        pyautogui.press("esc")
        pyautogui.write(expression, interval=0.05)

        print("Calculating...")
        pyautogui.press("enter")
        time.sleep(1)

        print("Reading result...")
        pyautogui.hotkey("ctrl", "c")
        time.sleep(1)

        result = pyperclip.paste().strip()

        print("Retrieved result:", result)

        if not result:
            return "Could not retrieve result"

        return f"{expression} = {result}"
        

    except Exception as e:
        return str(e)



@tool
def get_datetime() -> str:
    "Getting date and time"
    now=datetime.now()
    return now.strftime("Date: %Y-%m-%d\nTime now: %I:%M:%S %p ")

@tool
def open_nb(text: str) -> str:
    "Opening notebook to write.."
    try:
        subprocess.Popen(["notepad.exe"])
        time.sleep(2)
        windows=gw.getWindowsWithTitle("Notepad")
        if windows:
            windows[0].activate()
            time.sleep(0.5)

        pyperclip.copy(text)
        pyautogui.hotkey("ctrl", "v")
        return("Done")

    except Exception as e:
        return str(e)



@tool
def search_file(loc: str, extension:str) -> str:  #only pdf/txt
    "Searching for file"

    if not os.path.isdir(loc):
        return "Directory not found"

    try:
        matches=[]
        for root, dirs, files in os. walk(loc):
            for f in files:
                if extension.startswith("."):
                    matched= f.lower().endswith(extension.lower())
                elif "*" in extension or "?" in extension:
                    matched=fnmatch.fnmatch(f.lower(), extension.lower())
                else:
                    matched=extension.lower() in f.lower()

                if matched:
                    matches.append(os.path.join(root, f))
        if not matches:
            return "No matching files found"

        return(f"Found {len(matches)} matches:\n" + "\n".join(matches[:100]))

    except Exception as e:
        return str(e)



@tool
def create_file(loc: str, name: str, body: str)-> str:
    "Creating file"

    try:
        if not os.path.isdir(loc):
                return "Directory not found"

        if os.path.basename(name) != name:
            return "Only filenames are accepted. not directories"

        if not name.lower().endswith(".txt"):
            return "Unsupported file type (Only .txt)"

        filepath=os.path.join(loc, name)
        if os.path.exists(filepath):
            return ("File already exists" + filepath)

        with open(filepath, "w", encoding="utf-8") as file:
            file.write(body)

        return "File created successfully"

    except Exception as e:
        return str(e)




@tool
def get_sysinfo() -> str:
    "Fetching system information"

    try:
        os= platform.system()
        ver= platform.version()
        prc= platform.processor()

        cpu=psutil.cpu_count(logical=False)
        logical= psutil.cpu_count(logical=True)

        memory=psutil.virtual_memory()
        return f"""
        
Sytem information: 
    OS: {os}
    OS version: {ver}

    Processor: {prc}
    Physical CPU cores: {cpu}
    Logical CPU Cores: {logical}

    Total RAM: {memory.total/(1024**3):.2f}GB
    Available RAM: {memory.available/(1024**3):.2f}GB
    RAM usage: {memory.percent}%
        """

    except Exception as e:
        return str(e)


tools=[
    calculator, get_datetime, open_nb, search_file, create_file, get_sysinfo
]

llm_tools= llm.bind_tools(tools)
tool_map={
    tool.name: tool for tool in tools
}

print("All 6 tools successful")



def run_agent(inp):
    msg=[SystemMessage(content="""
You are a windows multi tool AI assistant.
You have six tools available:

1. calculator : use for every mathemical calculation
2. get_datetime : use when current date and time is asked.
3. open_nb : use when asked to open Notepad and write text.
4. search_file : use when asked to find files or file extension. use the specified directory
5. create_file : use when asked to create a text file. extract the directory, filename and context
6. get_sysinfo : use when asked about computer specification

IMPORTANT:
- always use appropriate tool.
- never invent tool results.
- report the actual tool output.
- if a tool fails, clearly repport the failure.
- do not claim an action succeeded unless its tool confirms it.
"""), HumanMessage(content=inp)]

    for s in range(8):
        response = llm_tools.invoke(msg)

        msg.append(response)
        if not response.tool_calls:
            return response.content

        for call in response.tool_calls:
            tool= call["name"]
            if tool not in tool_map:
                result="Unknown tool" + tool
            else:
                print("Executing tool:" + tool)
                result= tool_map[tool].invoke(
                    call["args"]
                )
            print("\nOutputs: ")
            print(result)

            msg.append(ToolMessage(
                content=str(result),
                tool_call_id=call["id"]
            ))

    return "Max agent execution steps reached!!!!!"





if __name__== "__main__":
    print("\nMulti tool AI agent")
    print("="*70)

    print("Type 'exit' to stop..")
    while True:
        inp=input("\nEnter query: ")
        if inp.lower().strip() == "exit":
            print("Agent stopped")
            break
        ans=run_agent(inp)
        print("\nAI agent Answer:")
        print(ans)
