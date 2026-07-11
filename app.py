from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from models import MealRequest
from validation import validate_request, ValidationError
from prompts import generate_prompt
from llm import llm_service

app = FastAPI(
    title="AI Meal Planner",
    description="PromptWars AI Meal Planner",
    version="1.0.0"
)

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.post("/generate")
async def generate(request: MealRequest):

    try:

        validate_request(request)

        prompt = generate_prompt(request)

        response = llm_service.generate_meal_plan(prompt)

        return response

    except ValidationError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )