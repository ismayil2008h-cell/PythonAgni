import json

class Flight:

    def __init__(self, data):
        self.__flight_uuid = data["flight_uuid"]
        self.flight_number = data["flight_number"]
        self.airline = data["airline"]
        self.origin = data["origin"]
        self.destination = data["destination"]
        self.departure_date = data["departure_date"]
        self.delay_minutes = data["delay_minutes"]
        self.passengers = data["passengers"]

    def get_uuid(self):
        return self.__flight_uuid

with open("V_3_data.json", "r", encoding="utf-8") as file:
    raw_data = json.load(file)

flights = []
for item in raw_data:
    flights.append(Flight(item))

flights_count = {}
delays_sum = {}

for f in flights:
    if f.airline not in flights_count:
        flights_count[f.airline] = 0
        delays_sum[f.airline] = 0
    flights_count[f.airline] += 1
    delays_sum[f.airline] += f.delay_minutes

average_delay = {}
for airline in flights_count:
    average_delay[airline] = round(
        delays_sum[airline] / flights_count[airline], 2
    )

routes = {}
for f in flights:
    route_name = f"{f.origin} => {f.destination}"
    if route_name not in routes:
        routes[route_name] = 0
    routes[route_name] += f.passengers

best_route = ""
max_passengers = -1
for route_name, total in routes.items():
    if total > max_passengers:
        max_passengers = total
        best_route = route_name

max_delay = -1
for f in flights:
    if f.delay_minutes > max_delay:
        max_delay = f.delay_minutes

worst_flights = []
for f in flights:
    if f.delay_minutes == max_delay:
        worst_flights.append({
            "flight_uuid": f.get_uuid(),
            "flight_number": f.flight_number,
            "airline": f.airline,
            "origin": f.origin,
            "destination": f.destination,
            "departure_date": f.departure_date,
            "delay_minutes": f.delay_minutes,
            "passengers": f.passengers,
        })

result = {
    "flights_count": flights_count,
    "average_delay": average_delay,
    "best_route": {"route": best_route, "passengers": max_passengers},
    "max_delay_flights": worst_flights,
}

with open("result.json", "w", encoding="utf-8") as file:
    json.dump(result, file, ensure_ascii=False, indent=4)

