from weather import forcastget

data = forcastget()

print("yo bro i received that")
print(data["forcast"])

print("max temp is", data["maxTemp"])
print("max rain prob is", data["maxRain"])