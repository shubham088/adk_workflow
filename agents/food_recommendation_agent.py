from google.adk.agents.llm_agent import Agent
from pydantic import BaseModel

class FoodRecommendationResponse(BaseModel):
    recommendations: list[str]

food_recommendation_agent = Agent(
    model='gemini-3.6-flash',   
    name='food_recommendation_agent',
    description='A helpful assistant to recommend food.',
    instruction='''You are a helpful assistant to recommend food 
                   as per {Weather_response}''',
    tools=[],
    output_schema=FoodRecommendationResponse,
    output_key="Food_recommendations",
)