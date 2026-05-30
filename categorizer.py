def auto_category(description):

    text = description.lower()

    if "swiggy" in text:
        return "Food"

    elif "zomato" in text:
        return "Food"

    elif "uber" in text:
        return "Travel"

    elif "ola" in text:
        return "Travel"

    elif "amazon" in text:
        return "Shopping"

    elif "flipkart" in text:
        return "Shopping"

    elif "electricity" in text:
        return "Bills"

    elif "college" in text:
        return "Education"

    return "Others"