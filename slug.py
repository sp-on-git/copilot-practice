# convert product codes to slugs, following theses examples:
# "Red Shirt XL" -> "red-shirt-xl"
# "Blue Jeans 32/34" -> "blue-jeans-32-34"
def product_code_to_slug(product_code):
    import re

    # Convert to lowercase
    slug = product_code.lower()
    # Replace spaces and slashes with hyphens
    slug = re.sub(r'[ /]+', '-', slug)
    # Remove any characters that are not alphanumeric or hyphens
    slug = re.sub(r'[^a-z0-9-]', '', slug)
    # Remove leading and trailing hyphens
    slug = slug.strip('-')
    return slug

# function to convert product codes to slugs
def convert_to_slug(product_code):
    return product_code_to_slug(product_code)

# make a function for dates
def date_to_slug(date):
    import re

    # Convert to lowercase
    slug = date.lower()
    # Replace spaces and slashes with hyphens
    slug = re.sub(r'[ /]+', '-', slug)
    # Remove any characters that are not alphanumeric or hyphens
    slug = re.sub(r'[^a-z0-9-]', '', slug)
    # Remove leading and trailing hyphens
    slug = slug.strip('-')
    return slug

# make a function that converts any given date to local time. It should only accept a date in format like "YYYY-MM-DD HH:MM:SS" and return a string in the same format but in local time. If the input is not in the correct format, it should raise a ValueError.
def convert_to_local_time(date_str):    
    from datetime import datetime, timezone

    # Define the expected format
    expected_format = "%Y-%m-%d %H:%M:%S"

    try:
        # Parse the input date string to a naive datetime object
        naive_datetime = datetime.strptime(date_str, expected_format)
    except ValueError:
        raise ValueError(f"Input date '{date_str}' is not in the expected format 'YYYY-MM-DD HH:MM:SS'.")

    # Assume the input date is in UTC and convert it to local time
    utc_datetime = naive_datetime.replace(tzinfo=timezone.utc)
    local_datetime = utc_datetime.astimezone()

    # Return the local time as a string in the same format
    return local_datetime.strftime(expected_format)