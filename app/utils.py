import string


def get_missing_fields(template_text, data):

    formatter = string.Formatter()

    placeholders = set()

    for _, field_name, _, _ in formatter.parse(template_text):

        if field_name:
            placeholders.add(field_name)

    missing = []

    for field in placeholders:

        if field not in data or not data[field]:
            missing.append(field)

    return missing