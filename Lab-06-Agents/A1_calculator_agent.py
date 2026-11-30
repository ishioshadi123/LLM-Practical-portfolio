import time
import subprocess
import re

import pyautogui
import pyperclip
import pygetwindow as gw
from pywinauto import Desktop

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage

pyautogui.PAUSE = 0.2
pyautogui.FAILSAFE = True

#init LLM
llm=ChatOllama(
    model="llama3.2:3b",
    temperature=0
)
print("Llama 3.2 model initialized!")

#calculator tool

@tool
def calculator(expression: str) -> str:
    """
    Performs calculations using Windows Calculator.
    """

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
        return f"Calculator error: {str(e)}"



#reg too w LLM
tools=[calculator]
llm_with_tools=llm.bind_tools(tools)
print("Calculator tool registered!")

def run_agent(user_inp):
    msg=[(
        "system",
        "You are an AI calculator assistant. "
        "For every mathematical calculation, use the calculator tool. "
        "Do not calculate the answer yourself. "
        "Return the final result clearly."), HumanMessage(content=user_inp)
    ]

    for step in range(5):
        response= llm_with_tools.invoke(msg)
        msg.append(response)

        if not response.tool_calls:
            return response.content
        for tool_call in response.tool_calls:
            if tool_call["name"]=="calculator":
                result=calculator.invoke(
                    tool_call["args"]
                )

                print("\nCalculator tool output:")
                print(result)

                msg.append(
                    ToolMessage(
                        content=str(result),
                        tool_call_id = tool_call["id"]
                    )
                )

    return "Agent stopeed!! max exe steps reached"   



if __name__ == "__main__":

    print("\n================================")
    print("       AI CALCULATOR AGENT")
    print("================================")

    print("Type 'exit' to stop the agent.")

    while True:

        user_input = input("\nEnter your calculation: ")

        if user_input.lower() == "exit":
            print("Agent stopped.")
            break

        answer = run_agent(user_input)

        print("\nAI Agent Final Answer:")
        print(answer)