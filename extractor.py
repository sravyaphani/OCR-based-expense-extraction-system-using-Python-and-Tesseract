import re

def extract_store_name(cleaned_text):
    """
    Extract probable store name from top portion of receipt.
    """

    # Take first 15 words only (store usually at top)
    words = cleaned_text.split()[:15]
    top_section = " ".join(words)

    # Stop at common keywords
    stop_keywords = ['gstin', 'bill', 'invoice', 'date']

    for keyword in stop_keywords:
        if keyword in top_section:
            top_section = top_section.split(keyword)[0]
            break

    return top_section.strip() if top_section else None


def extract_total(cleaned_text):
    pattern = r't[o0]t[a4]l?\s*[:\-]?\s*(\d+\.\d{1,2}|\d+)'

    match = re.search(pattern, cleaned_text)

    if match:
        return float(match.group(1))

    # Fallback: get the largest number in receipt
    numbers = re.findall(r'\d+\.\d{2}', cleaned_text)
    if numbers:
        return float(max(numbers))

    return None


def extract_date(cleaned_text):
    pattern = r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4}'
    matches = re.findall(pattern, cleaned_text)

    if matches:
        return matches[0]

    # Fallback: look for pattern like /09/25
    partial_pattern = r'[/-]\d{1,2}[/-]\d{2,4}'
    partial_match = re.search(partial_pattern, cleaned_text)

    if partial_match:
        return partial_match.group()

    return None

