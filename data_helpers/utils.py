
def clean_text(text: str) -> str:
    """
    Remove unnecessary spaces from text.
    """
    return " ".join(text.split())


def calculate_average(numbers: list) -> float:
    """
    Calculate the average of a list of numbers.
    """
    if not numbers:
        raise ValueError("The list cannot be empty.")

    return sum(numbers) / len(numbers)


def remove_duplicates(items: list) -> list:
    """
    Remove duplicate elements while preserving their order.
    """
    result = []
    seen = set()

    for item in items:
        if item not in seen:
            result.append(item)
            seen.add(item)

    return result
