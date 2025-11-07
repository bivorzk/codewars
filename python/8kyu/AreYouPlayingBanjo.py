def are_you_playing_banjo(name):
    a = name.lower()
    if a[0] == "r":
        return name + " plays banjo"
    else:
        return name + " does not play banjo"