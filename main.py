def add(number_1, number_2):
    try:
        return number_1 + number_2
    except TypeError:
        print("Error: Both inputs must be numbers")
        return None

def multiply(number_1, number_2):
    try:
        return number_1 * number_2
    except TypeError:
        print("Error: Both inputs must be numbers")
        return None

def subtract(number_1, number_2):
    try:
        return number_1 - number_2
    except TypeError:
        print("Error: Both inputs must be numbers")
        return None

def division(number_1, number_2):
    try:
        return number_1 / number_2
    except ZeroDivisionError:
        print("Cannot divide by 0 if second number is 0")
        return None
    except TypeError:
        print("Error: Both inputs must be numbers")
        return None

user_input = input("ask any calculation : ")

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

add_tool = types.FunctionDeclaration(
    name="add",
    description="Adds two numbers",
    parameters={
        "type": "OBJECT",
        "properties": {
            "number_1": {"type": "NUMBER"},
            "number_2": {"type": "NUMBER"}
        },
        "required": ["number_1", "number_2"]
    }
)

multiply_tool = types.FunctionDeclaration(
    name="multiply",
    description="multiplies two numbers",
    parameters={
        "type": "OBJECT",
        "properties": {
            "number_1": {"type": "NUMBER"},
            "number_2": {"type": "NUMBER"}
        },
        "required": ["number_1", "number_2"]
    }
)

subtract_tool = types.FunctionDeclaration(
    name="subtract",
    description="subtracts the second nymber from the first",
    parameters={
        "type": "OBJECT",
        "properties": {
            "number_1": {"type": "NUMBER"},
            "number_2": {"type": "NUMBER"}
        },
        "required": ["number_1", "number_2"]
    }
)

division_tool = types.FunctionDeclaration(
    name="division",
    description="divides the first number by the second",
    parameters={
        "type": "OBJECT",
        "properties": {
            "number_1": {"type": "NUMBER"},
            "number_2": {"type": "NUMBER"}
        },
        "required": ["number_1", "number_2"]
    }
)

# loading that 4 declarations to calculator_tool to 
# send gemini for understand what our 4 functions can do

calculator_tool = types.Tool(
    function_declarations=[
        add_tool,
        subtract_tool,
        multiply_tool,
        division_tool
    ]
)

# sending user question and calculator_tool 
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=user_input,
    config=types.GenerateContentConfig(
        tools=[calculator_tool]
    )
)

function_call = response.function_calls[0]

#print(function_call.name)
#print(function_call.args)

# ** will unpack the inside items .. 
# so it looks like  result = add(xx , xx) so python exicute it ...
if function_call.name == "add":
    result = add(**function_call.args)

elif function_call.name == "subtract":
    result = subtract(**function_call.args)

elif function_call.name == "multiply":
    result = multiply(**function_call.args)

elif function_call.name == "division":
    result = division(**function_call.args)

# This creates a message containing Python's function result.
function_response_part = types.Part.from_function_response(
    name=function_call.name,
    response={"result": result}
)

# "Here is the result returned by our Python function."
function_response_content = types.Content(
    role="user",
    parts=[function_response_part]
)

# ask gemini for give final answer 
final_response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=[
        user_input,
        response.candidates[0].content,
        function_response_content
    ],
    config=types.GenerateContentConfig(
        tools=[calculator_tool]
    )
)

print(final_response.text)