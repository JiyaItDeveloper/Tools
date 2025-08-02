# #Tool Calling using LLM

from agents import Agent, Runner,function_tool
from main import config
import os
from dotenv import load_dotenv
import requests

load_dotenv()
api_key = os.getenv('WEATHER_API_KEY')

@function_tool
def get_weather(city:str) ->str:
    response = requests.get(f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}")
    data =response.json()
    return f"The current weather in {city} is {data['current']['temp_c']}°C with {data['current']['condition']['text']}."     #Hardcoded for demo purposes

agent = Agent(
    name="Weather Agent",
    instructions="You are a helpful assistant. Your task is to help the user with their queries.",
    tools=[get_weather],

)

result = Runner.run_sync(agent,
                        'what is the current weather of peshawar today?',
                          run_config=config)


print(result.final_output)




# # @function_tool
# # def get_exchange_rate():
# #     return 'THe rate is 1 USD = 280 PKR'     #Hardcoded for demo purposes


#                         #  'who is the founder of Nepal?',
#                         # 'what is the conversion rate of 1 USD to PKR?',
#                         # 'what is todays date?',
#                         # "what is the weather in Islamabad?",
# # tools=[get_exchange_rate],




