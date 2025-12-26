data = """MainSt,Downtown,450,100
100 Broadway,Downtown,300,50
OakAve,Suburbs,100,20
PineRd,Suburbs,50,10
Hwy101,Highway,800,400
Error,Line,Missing,Data
MarketSt,Downtown,500,200"""

file = open("traffic_survey.txt", "w")
file.write(data)
file.close()

def analyze_traffic_flow(filename):
    district_totals = {}
    congested_streets = []
    file = open(filename, "r")
    for line in file:
        try:
            parts = line.strip().split(",")
            street = parts[0]
            district = parts[1]
            cars = int(parts[2])
            trucks = int(parts[3])
            total = cars + trucks
            if district in district_totals:
                district_totals[district] = district_totals[district] + total
            else:
                district_totals[district] = total
            if total > 500:
                congested_streets.append(street + " (" + str(total) + " vehicles)")
        except:
            continue
    file.close()
    return district_totals, congested_streets

def write_traffic_report(district_totals, congested_streets):
    file = open("traffic_report.txt", "w")
    file.write("DISTRICT TRAFFIC VOLUME\n\n")
    for district in district_totals:
        file.write(district + ": " + str(district_totals[district]) + "\n")
    file.write("\nCONGESTED STREETS (> 500 vehicles)\n")
    for street in congested_streets:
        file.write(street + "\n")
    file.close()

district_totals, congested_streets = analyze_traffic_flow("traffic_survey.txt")
write_traffic_report(district_totals, congested_streets)
