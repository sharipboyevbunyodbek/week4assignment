def road_toll(distance_km, vehicle_class, time_of_day="offpeak", has_pass=False):
    if vehicle_class == "motorbike":
        rate = 120
    elif vehicle_class == "car":
        rate = 250
    elif vehicle_class == "van":
        rate = 400
    elif vehicle_class == "truck":
        rate = 700
    toll = distance_km * rate
    if time_of_day == "peak":
        toll = toll * 1.30
    elif time_of_day == "night":
        toll = toll * 0.80
    if distance_km > 100:
        toll = toll * 0.90
    if has_pass == True:
        toll = toll * 0.85
    return round(toll)
print(road_toll(50, "car"))
print(road_toll(50, "car", "peak"))
print(road_toll(150, "truck", "offpeak", True))
print(road_toll(80, "van", "night"))