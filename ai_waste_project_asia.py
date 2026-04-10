import csv
import matplotlib.pyplot as plt

city_database = {}

with open("asia_cities_waste.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        city_database[row["city"].lower()] = {
            "aqi": int(row["aqi"]),
            "waste": int(row["waste"]),
            "segregation": int(row["segregation"]),
            "sources": row["sources"].split("|")
        }

def air_quality_category(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Satisfactory"
    elif aqi <= 200:
        return "Moderate"
    elif aqi <= 300:
        return "Poor"
    elif aqi <= 400:
        return "Very Poor"
    else:
        return "Severe"

def suggestions(aqi, waste, segregation, sources):
    s = []
    if aqi > 200:
        s.append("Reduce vehicle usage and promote public transport.")
    if waste > 10000:
        s.append("Build large composting and recycling plants.")
    if segregation < 50:
        s.append("Improve waste segregation awareness.")
    if "industrial" in sources:
        s.append("Apply strict industrial emission rules.")
    if "waste_burning" in sources:
        s.append("Completely ban open waste burning.")
    return s

def generate_report(city):
    data = city_database[city]
    print("\nAI Waste & Pollution Report")
    print("City:", city.capitalize())
    print("AQI:", data["aqi"], air_quality_category(data["aqi"]))
    print("Daily Waste:", data["waste"], "tonnes")
    print("Segregation:", data["segregation"], "%")
    print("Sources:", ", ".join(data["sources"]))
    print("Suggestions:")
    for s in suggestions(data["aqi"], data["waste"], data["segregation"], data["sources"]):
        print("-", s)

def plot_aqi():
    plt.bar(city_database.keys(), [city_database[c]["aqi"] for c in city_database])
    plt.xticks(rotation=90)
    plt.title("AQI Comparison - Asian Cities")
    plt.show()

def plot_waste():
    plt.bar(city_database.keys(), [city_database[c]["waste"] for c in city_database])
    plt.xticks(rotation=90)
    plt.title("Waste Generation - Asian Cities")
    plt.show()

def plot_sources(city):
    src = city_database[city]["sources"]
    plt.pie([1]*len(src), labels=src, autopct="%1.1f%%")
    plt.title("Pollution Sources - " + city.capitalize())
    plt.show()

city = input("Enter any Asian city: ").lower()

if city in city_database:
    generate_report(city)
    plot_aqi()
    plot_waste()
    plot_sources(city)
else:
    print("City not found. Add it in CSV file.")