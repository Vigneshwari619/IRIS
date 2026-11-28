import os
from elevenlabs.conversational_ai.conversation import ClientTools
from langchain_community.tools import DuckDuckGoSearchRun

def searchWeb(parameters):
    query= parameters.get("query")
    results= DuckDuckGoSearchRun().run(query)
    return results

def save_to_txt(parameters):
    file_name=parameters.get("filename")
    data=parameters.get("data")

    formatted_data=f"{data}"

    with open(file_name ,"a", encoding="utf-8") as file:
        file.write(formatted_data +"\n")



def shut_down(parameters=None):
    print("Shutting down...")
    os._exit(0)

client_tools = ClientTools()
client_tools.register("shutDown", shut_down)
client_tools.register("searchWeb", searchWeb)
client_tools.register("saveToTxt", save_to_txt)