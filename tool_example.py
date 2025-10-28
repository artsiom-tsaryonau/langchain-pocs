from typing import List

from langchain_core.messages import AIMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

@tool
def validate_user(user_id: int, addresses: List[str]) -> bool:
    """
        args:
            user_id: user identifier
            addresses: list of addresses

        returns: true or false
    """
    return True

llm = ChatOllama(
    model="gpt-oss:20b",
    validate_model_on_init=True,
    temperature=0
).bind_tools([validate_user])

result = llm.invoke(
    "Could you validate user 123? They previously lived at "
    "123 Fake St in Boston MA and 234 Pretend Boulevard in "
    "Houston TX."
)

tool_call = result.tool_calls[0] # one function here

match tool_call['name']:
    case "validate_user": 
        result = validate_user.invoke(tool_call)

print(result.content) # true
    


