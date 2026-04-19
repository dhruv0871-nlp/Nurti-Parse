import os
import json
from google import genai
from pydantic import BaseModel
from typing import List, Optional

# Define the schema using Pydantic for strict typing
class FoodItem(BaseModel):
    original_segment: str
    quantity: Optional[float]
    unit: Optional[str]
    food_item: str
    modifiers: List[str]

def parse_food_log(input_text: str):
    """
    Parses unstructured natural language food entries into structured JSON.
    Uses integrated transformer-based entity extraction.
    """
    
    # Initialize the client
    client = genai.Client(api_key=os.environ.get("API_KEY"))

    system_instruction = """
    You are an expert nutrition data scientist and NLP engine.
    Extract food items, quantities, units, and specific nutritional modifiers from the user input.

    Extraction Rules:
    - Quantity: Convert fractions (e.g., "half") to decimals (0.5). If no quantity is mentioned, default to None.
    - Unit: Identify standard units (grams, oz, cups) or natural units (slice, bowl, medium-sized).
    - Food Item: Identify the core ingredient.
    - Modifiers: Capture preparation methods (grilled, fried) or brand names mentioned.

    Return the result as a list of food items matching the schema.
    """

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=input_text,
        config={
            "system_instruction": system_instruction,
            "response_mime_type": "application/json",
            "response_schema": List[FoodItem],
        }
    )

    return response.parsed

if __name__ == "__main__":
    test_input = "I had two slices of whole grain toast with a tablespoon of peanut butter and half a large banana for breakfast."
    
    print(f"Parsing input: {test_input}\n")
    
    try:
        results = parse_food_log(test_input)
        print(json.dumps([item.model_dump() for item in results], indent=2))
    except Exception as e:
        print(f"Error during parsing: {e}")
