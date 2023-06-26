
async def second_to_date(Time: float):
    ElapsedTime = {
        "D": 0,
        "H": 0,
        "M": 0,
        "S": 0
    }
    Date = Time / 60
    while True:
        if Date >= 1440:
            ElapsedTime["D"] += 1
            Date -= 1440

        elif Date < 1440 and Date >= 60:
            ElapsedTime["H"] += 1
            Date -= 60

        elif Date < 60 and Date > 1:
            ElapsedTime["M"] += 1
            Date -= 1

        elif Date < 1:
            ElapsedTime["S"] = round(Date * 60)
            return ElapsedTime
