from models import MealRequest


class ValidationError(Exception):
    """Custom validation exception."""
    pass


def validate_request(request: MealRequest) -> None:
    """
    Validate the incoming meal planning request.
    Raises ValidationError if validation fails.
    """

    if request.budget <= 0:
        raise ValidationError("Budget must be greater than 0.")

    if request.people <= 0:
        raise ValidationError("Number of people must be greater than 0.")

    if request.cooking_time <= 0:
        raise ValidationError("Cooking time must be greater than 0.")

    if request.cooking_time > 240:
        raise ValidationError("Cooking time cannot exceed 240 minutes.")

    valid_diets = [
        "Vegetarian",
        "Vegan",
        "Non-Vegetarian"
    ]

    if request.diet not in valid_diets:
        raise ValidationError(
            f"Diet must be one of: {', '.join(valid_diets)}"
        )

    # Remove duplicates
    request.allergies = list(set(request.allergies))
    request.available_ingredients = list(set(request.available_ingredients))

    # Prevent excessively long inputs
    if len(request.available_ingredients) > 30:
        raise ValidationError(
            "Too many ingredients supplied."
        )

    if len(request.allergies) > 15:
        raise ValidationError(
            "Too many allergies supplied."
        )