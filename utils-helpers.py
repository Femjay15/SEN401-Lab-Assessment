def get_highest_score(data_list):
    """Returns the student dictionary with the highest score."""
    if not data_list:
        return None
    return max(data_list, key=lambda x: x["score"])

def get_lowest_score(data_list):
    """Returns the student dictionary with the lowest score."""
    if not data_list:
        return None
    return min(data_list, key=lambda x: x["score"])
