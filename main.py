from dotenv import load_dotenv
load_dotenv()
import os
from langchain_mistralai.chat_models import ChatMistralAI
from langchain.agents import create_agent
import subprocess
import sys
from langchain.tools import tool
from langchain.messages import HumanMessage
from langchain_tavily import TavilyClient


model=ChatMistralAI(model="mistral-medium-latest",api_key=os.getenv("MISTRAL_API_KEY"))

coder_agent=create_agent(model=model,tools=[],system_prompt=""""
You are a helpful experienced software developer.
You will be given a programming problem and you will write code to solve it.
will not write any explanations, only code. The code should be in Python.
You write code in proper comments and docstrings to explain your code.
you always mindset is edge cases and you always write code that is robust and handles edge cases.""")

@tool
def surfInternet(query:str)->str:
    """
    Use this tool to surf the internet and find the information you need to solve the problem.
    Args:
        query (str): the query to search on the internet as requiremnets for latest new search on Internet"""
    

    client=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    res=client.search(query=query)

    return str(res.results)

planer_agent=create_agent(model=model,tools=[surfInternet],system_prompt="""
you are experienced software architecture and you are a planner.
you will be given a programming problem and you will write a plan to solve it.
the plan should be in steps and each step should be clear and concise.
you will not write any code, only the plan.
your task is to breakdown the problem into smaller steps and write a plan to solve it.
the plan should be in proper comments and docstrings to explain your plan.""")

@tool
def execute_code(code:str)->str:
    """
    Use this tool to execute the python code and find out the code is working or not
    Args:
        code (str): the python code to execute
    """

    result=subprocess.run(
        [sys.executable, "-c", code],
        capture_output=True,
        text=True,
        timeout=30)


    return str({
        'stdout': result.stdout,
        'stderr': result.stderr,
        'returncode': result.returncode
})


tester_agent=create_agent(model=model,tools=[execute_code],system_prompt="""
You are experienced software tester and you are a tester.
You will be given a programming problem and you will write test cases to test the code.
the test cases should be in python and should use the unittest framework.
you will not write any code to solve the problem, only the test cases.""")


@tool
def panner_tool(problem_statement:str)->str:
    """
    Use this tool to get the plan to solve the problem
    Args:
        problem_statement (str): the programming problem statement
    """

    res= planer_agent.invoke({
        'messages':[HumanMessage(content=problem_statement)]
    })


    return res['messages'][-1].content


@tool
def coder_tool(plan:str)->str:
    """Use this tool to get the code to solve the problem based on the plan 
    Args:
        plan (str): the plan to solve the problem
    """

    res=coder_agent.invoke({
        'messages':[HumanMessage(content=plan)]
    })

    return res['messages'][-1].content 


@tool
def tester_tool(code:str)->str:
    """Use this tool to get the test cases to test the code
    Args:
        code (str): the code to test
    """

    res=tester_agent.invoke({
        'messages':[HumanMessage(content=code)]
    })

    return res['messages'][-1].content 


team_lead_agent=create_agent(
    model=model,
    tools=[panner_tool,coder_tool,tester_tool,execute_code],
    system_prompt="""
    you are a team lead and you have a team of software developer, planner and tester.
    you will be given a programming problem and your task is to assign tasks to your team members to solve the problem.
    you will use the tools to assign tasks to your team members and get the results from them.
    you will use the panner_tool to get the plan to solve the problem, then you will use the coder_tool to get the code to solve the problem based on the plan, then you will use the tester_tool to get the test cases to test the code, then you will use the execute_code tool to execute the code and find out if it is working or not.
    your goal is to solve the problem in the most efficient way possible."""
)


res=team_lead_agent.invoke({
    'messages':[HumanMessage(content="write a function to check if a number is prime or not")]
})


print(res['messages'][-1].pretty_print())