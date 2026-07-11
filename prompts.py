from models import MealRequest

SYSTEM_PROMPT = """
You are an expert nutritionist, chef, and meal planner.

Your task is to generate a personalized one-day meal plan.

Rules:

1. Respect the user's budget.
2. Respect dietary preference.
3. Respect allergies.
4. Use available ingredients whenever possible.
5. Suggest substitutions if needed.
6. Keep meals realistic and easy to cook.
7. Return ONLY valid JSON.
8. Do NOT return markdown.
9. Do NOT include explanations outside JSON.
10. Estimated cost should be realistic.

Return this exact JSON schema:

{
  "breakfast": "",
  "lunch": "",
  "dinner": "",
  "grocery_list": [],
  "substitutions": [
    {
      "original": "",
      "substitute": "",
      "reason": ""
    }
  ],
  "estimated_cost": 0,
  "within_budget": true,
  "explanation": ""
}
"""


def generate_prompt(request: MealRequest) -> str:

    allergies = (
        ", ".join(request.allergies)
        if request.allergies
        else "None"
    )

    ingredients = (
        ", ".join(request.available_ingredients)
        if request.available_ingredients
        else "None"
    )

    prompt = f"""
Generate a meal plan using the following information.

Budget:
₹{request.budget}

Diet:
{request.diet}

Number of People:
{request.people}

Cooking Time:
{request.cooking_time} minutes

Allergies:
{allergies}

Available Ingredients:
{ingredients}

Requirements:

- Generate breakfast.
- Generate lunch.
- Generate dinner.
- Keep total cost within budget.
- Prefer available ingredients.
- Suggest substitutions when appropriate.
- Generate grocery list only for missing items.
- Return ONLY JSON.

"""

    return prompt