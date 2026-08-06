arr=[
    {
        'Junction ID': 'J001',
        'Vehicle Count': 1200,
        'Average Speed': 40,
        'Accident Count': 2,
        'Signal Delay': 60,
        'Pollution Index': 85,
        'Peak Hour Traffic': 1500
    },
    {
        'Junction ID': 'J002',
        'Vehicle Count': 1800,
        'Average Speed': 30,
        'Accident Count': 5,
        'Signal Delay': 90,
        'Pollution Index': 110,
        'Peak Hour Traffic': 2200
    },
    {
        'Junction ID': 'J003',
        'Vehicle Count': 900,
        'Average Speed': 45,
        'Accident Count': 1,
        'Signal Delay': 40,
        'Pollution Index': 70,
        'Peak Hour Traffic': 1200
    },
    {
        'Junction ID': 'J004',
        'Vehicle Count': 2000,
        'Average Speed': 25,
        'Accident Count': 6,
        'Signal Delay': 100,
        'Pollution Index': 130,
        'Peak Hour Traffic': 2500
    },
    {
        'Junction ID': 'J005',
        'Vehicle Count': 1500,
        'Average Speed': 35,
        'Accident Count': 3,
        'Signal Delay': 70,
        'Pollution Index': 95,
        'Peak Hour Traffic': 1800
    }
]

#CALCULATING CONGESTION SCORE
for i in arr:
    i['Congestion']=(i['Vehicle Count'] * i['Signal Delay']) / i['Average Speed']

print('Congestion Score: ')
for i in arr:
    print(i['Junction ID'], i['Congestion'])

# RANK JUNCTIONS
arr.sort(key=lambda x: x['Congestion'], reverse=True)
print('\n Rankings: ')
rank=1
for i in arr:
    print(rank, i['Junction ID'], i['Congestion'])
    rank+=1

# IDENTIFYING ACCIDENT-PRONE AREAS
print('\n Accident Prone Areas: ')
for i in arr:
    if i['Accident Count']>=3:
        print(i['Junction ID'])

# DISPLAYING HEAVILY POLLUTED JUNCTIONS
print('\n Heavily Polluted Junctions: ')
for i in arr:
    if i['Pollution Index']>100:
        print(i['Junction ID'])

# CALCULATING CITY AVERAGE CONGESTION
total=0
for i in arr:
    total+=i['Congestion']
print('\n City Average Congestion: ', total/len(arr))

# FINDING THE BUSIEST JUNCTION
busy=arr[0]
for i in arr:
    if i['Peak Hour Traffic']>busy['Peak Hour Traffic']:
        busy=i
print('\n Busiest Junction: ')
print(busy['Junction ID'], busy['Peak Hour Traffic'])

# GENERATING TRAFFIC ALERTS
print('\n Traffic Alerts: ')
for i in arr:
    if i['Congestion'] > 4000:
        print(i['Junction ID'], 'High Congestion')

# SAVING ALERTS INTO A FILE
file=open('traffic_alerts.txt', 'w')
for i in arr:
    if i['Congestion']>4000:
        file.write(i['Junction ID'] + ' High Congestion\n')
file.close()

# SORTING THE JUNCTIONS
arr.sort(key=lambda x: x['Congestion'], reverse=True)
print('\n Sorted Junctions: ')
for i in arr:
    print(i['Junction ID'], i['Congestion'])

# DISPLAYING THE TOP 5 CONGESTION POINTS
print('\n The Top 5 Congestion Points: ')
for i in arr[:5]:
    print(i['Junction ID'], i['Congestion'])
