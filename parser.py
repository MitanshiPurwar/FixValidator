from fix_dictionary import FIX_TAGS, ENUMS


def parse_fix_message(message):

    message = message.replace('\x01', '|')
    message = message.replace('^A', '|')

    fields = message.split('|')

    parsed = []

    for field in fields:

        if '=' not in field:
            continue

        tag, value = field.split('=', 1)

        field_name = FIX_TAGS.get(tag, "Unknown Tag")

        meaning = ""

        if tag in ENUMS:
            meaning = ENUMS[tag].get(value, "")

        parsed.append({
            "Tag": tag,
            "Field": field_name,
            "Value": value,
            "Meaning": meaning
        })

    return parsed