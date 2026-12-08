"""Per-brand defaults for the Feb 2027 growth rules (see GROWTH_RULES.md).

    from extras_growth import first_comment
    first_comment("BO", question="Did you know your ears do this?")
    first_comment("IZ_ULTRA", idiom="a piece of cake")
    first_comment("IZ_MOT", next_title="Keep Going")
"""
NUDGE = {"BO": "New weird fact every day", "WL": "New experiment every day",
         "IZ_ULTRA": "New idiom every day", "IZ_MOT": ["A new song every Sunday", "Follow for the next one"]}


def first_comment(brand, question=None, idiom=None, next_title=None):
    """A question or a tease for the first comment. Never a subscribe/follow link."""
    if question:
        return question
    if brand == "BO":
        return "Did you already know this one? Yes or no 👇"
    if brand == "WL":
        return "Which one did you guess? 👇"
    if brand == "IZ_ULTRA":
        return f'When did you last say "{idiom}"? Tell us 👇' if idiom else "Which idiom should we sing next? 👇"
    if brand == "IZ_MOT":
        base = "Which line hit you hardest? 👇"
        return f'{base} Next Sunday: "{next_title}" 👀' if next_title else base
    raise ValueError(brand)
