import sqlite3
import ast
import operator
import re
from datetime import datetime
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
import pyperclip
import pyautogui
import time
import subprocess
import pygetwindow as gw


db= "agent_memo.db"

def memo_init():
    conn= sqlite3.connect(db)
    cursor=conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS memories(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT,
            information TEXT,
            created_at TEXT
        )
    """)

    cursor.execute("""
            CREATE TABLE IF NOT EXISTS conversations(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                u_msg TEXT,
                created_at TEXT
            )
        """)

    conn.commit()
    conn.close()

memo_init()
print("SQLite memory database initialized")



def store_info(msg):
    conn=sqlite3.connect(db)
    cursor=conn.cursor()

    now=datetime.now().isoformat()
    cursor.execute("""
        INSERT INTO conversations (u_msg, created_at) VALUES(?,?)
""", (msg, now))

    name_match=re.search(
        r"\bmy name is\s+([A-Za-z][A-Za-z . '-]{0,49})", msg, re.IGNORECASE
    )

    if name_match:
        name=name_match.group(1).strip().rstrip(" .!?")
        cursor.execute("""
            INSERT INTO memories (category, information, created_at)
            VALUES(?,?,?)
    """, ("name", name, now))

    conn.commit()
    conn.close()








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
def memo_search(query:str) -> str:
    "Search memory and conversation history"

    conn=sqlite3.connect(db)
    cursor=conn.cursor()

    query_low= query.lower()

    if "name" in query_low or "who am i" in query_low:
        cursor.execute("""
        SELECT information FROM memories WHERE category='name'
        ORDER BY id DESC
        LIMIT 1
""")

        result = cursor.fetchone()
        conn.close()

        if result:
            return f"User's recently stored name is {result[0]}"

        return "No name is stored"


    keywords=[
        word for word in re.findall(r'\w+', query_low)
        if len(word)>2
    ]

    if not keywords:
        conn.close()
        return "No useful keyword in query"
    conditions= "OR".join(
        ["u_msg LIKE ?" for _ in keywords]
    )
    parameters=[f"%{word}%" for word in keywords]
    cursor.execute(f"""
        SELECT u_msg FROM conversations WHERE {conditions} ORDER BY id DESC LIMIT 5
    """, parameters)

    rows= cursor.fetchall()
    conn.close()

    if not rows:
        return "No relevant memory found"

    return "\n".join(row[0] for row in rows)




llm=ChatOllama(model="llama3.2:3b", temperature=0)
print("Llama 3.2 initialized")

tools=[
    calculator, memo_search
]
tool_map={
    item.name: item for item in tools
}
llm_tools= llm.bind_tools(tools)


def run_agent(inp):
    store_info(inp)

    msg=[SystemMessage(content="""
You are an AI assistant with persistent SQLite memory.

You have two tools:
1. calculator:
    use for all mathematical calculations

2. memo_search:
    use whenver the user ask about previous personal information or something they told you earlier

IMPORTANT:
- Always search memory before answering questions about previously provided perdonal information
- Never invent memories
- If information is not stored, say you can not find it
- Use the actual calculator result.
- Clearly report tool failure
"""), HumanMessage(content=inp)]

    for s in range(5):
        response = llm_tools.invoke(msg)

        msg.append(response)
        if not response.tool_calls:
            return response.content

        for call in response.tool_calls:
            tool= call["name"]
            if tool not in tool_map:
                result="Unknown tool" + tool
            else:
                args= call["args"]
                if tool == "calculator":
                    if "calculation" in args and "expression" not in args:
                        args["expression"] = args.pop("calculation")

                result= tool_map[tool].invoke(args)


            msg.append(ToolMessage(
                content=str(result),
                tool_call_id=call["id"]
            ))

    return "Max agent execution steps reached!!!!!"



if __name__== "__main__":
    print("\nAI agent with Memory")
    print("="*70)

    print("Type 'exit' to stop..")
    while True:
        inp=input("\nYou: ")
        if inp.lower().strip() == "exit":
            print("Agent stopped")
            break
        ans=run_agent(inp)
        print("\nAI agent:")
        print(ans)


    