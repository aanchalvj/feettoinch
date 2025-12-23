def convert(feetInches):
    parts = feetInches.split(" ")
    feet = int(parts[0])
    inches = int(parts[1])
    return feet, inches
def meters(feet, inches):
    meters = feet *0.3048 + inches*0.0254
    return meters