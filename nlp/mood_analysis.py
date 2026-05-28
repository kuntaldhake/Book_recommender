def detect_mood(text):

    text = text.lower()

    if any(word in text for word in [
        "sad",
        "depressed",
        "lonely"
    ]):

        return "emotional healing books"

    elif any(word in text for word in [
        "happy",
        "fun",
        "excited"
    ]):

        return "adventure fantasy"

    elif any(word in text for word in [
        "love",
        "romantic"
    ]):

        return "romantic fiction"

    elif any(word in text for word in [
        "stress",
        "anxiety"
    ]):

        return "motivational self-help"

    else:

        return ""