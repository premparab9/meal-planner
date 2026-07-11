from typing import List
from pydantic import BaseModel, Field


class MealRequest(BaseModel):
    budget: float = Field(..., gt=0, description="Maximum meal budget")
    diet: str
    people: int = Field(..., gt=0)
    cooking_time: int = Field(..., gt=0)
    allergies: List[str] = []
    available_ingredients: List[str] = []


class Substitution(BaseModel):
    original: str
    substitute: str
    reason: str


class MealResponse(BaseModel):
    breakfast: str
    lunch: str
    dinner: str
    grocery_list: List[str]
    substitutions: List[Substitution]
    estimated_cost: float
    within_budget: bool
    explanation: str