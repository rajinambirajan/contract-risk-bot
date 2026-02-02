import re

def split_into_clauses(text):
    """
    Splits contract text into clauses using numbering and line breaks
    """
    # Remove extra spaces
    text = re.sub(r'\n+', '\n', text)

    # Split based on clause numbers like 1., 1.1, 2., etc.
    clauses = re.split(r'\n(?=\d+\.|\d+\.\d+)', text)

    cleaned_clauses = []
    for clause in clauses:
        clause = clause.strip()
        if len(clause) > 30:   # ignore very small junk lines
            cleaned_clauses.append(clause)

    return cleaned_clauses
