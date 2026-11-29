def clean_grades(values):

    return [v for v in values if isinstance(v, (int, float)) and 0 <= v <= 20]


def average(values):

    if not values:
        return None
    return sum(values) / len(values)


def mention(avg):

    if avg is None:
        return "Aucune note"
    if avg < 10:
        return "Insuffisant"
    if avg < 14:
        return "Moyen"
    return "Bien"

def max_grade(values):
    """Retourne la plus grande note ou None."""
    if not values:
        return None
    return max(values)
