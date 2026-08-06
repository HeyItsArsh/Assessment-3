arr=[
    {
        'Machine ID': 'M001',
        'Plant Name': 'Plant A',
        'Operating Hours': 500,
        'Downtime': 50,
        'Energy': 1200,
        'Units Produced': 9000,
        'Maintenance Cost': 60000
    },
    {
        'Machine ID': 'M002',
        'Plant Name': 'Plant B',
        'Operating Hours': 450,
        'Downtime': 80,
        'Energy': 1000,
        'Units Produced': 6000,
        'Maintenance Cost': 90000
    },
    {
        'Machine ID': 'M003',
        'Plant Name': 'Plant A',
        'Operating Hours': 400,
        'Downtime': 40,
        'Energy': 900,
        'Units Produced': 8000,
        'Maintenance Cost': 50000
    },
    {
        'Machine ID': 'M004',
        'Plant Name': 'Plant C',
        'Operating Hours': 550,
        'Downtime': 30,
        'Energy': 1300,
        'Units Produced': 10000,
        'Maintenance Cost': 70000
    }
]

# CALCULATING MACHINE EFFICIENCY
for i in arr:
    i['Efficiency']=i['Units Produced'] / (i['Operating Hours'] - i['Downtime'])
print('Machine Efficiency: ')
for i in arr:
    print(i['Machine ID'], i['Efficiency'])

# CALCULATING PRODUCTION COST PER UNIT
for i in arr:
    i['Cost Per Unit']=i['Maintenance Cost']/i['Units Produced']
print('\n Production Cost Per Unit: ')
for i in arr:
    print(i['Machine ID'], i['Cost Per Unit'])

# IDENTIFYING INEFFICIENT MACHINES
print('\n Inefficient Machines: ')
for i in arr:
    if i['Efficiency']<20:
        print(i['Machine ID'])

# IDENTIFYING MACHINE WITH HIGHEST MAINTENANCE COST
high=arr[0]
for i in arr:
    if i['Maintenance Cost']>high['Maintenance Cost']:
        high=i
print('\n Highest Maintenance Cost Machines: ')
print(high['Machine ID'], high['Maintenance Cost'])

# CALCULATING PLANT-WISE EFFICIENCY
plant={}
count={}
for i in arr:
    if i['Plant Name'] not in plant:
        plant[i['Plant Name']]=0
        count[i['Plant Name']]=0
    plant[i['Plant Name']]+=i['Efficiency']
    count[i['Plant Name']]+=1
print('\n Plant-Wise Efficiency: ')
for i in plant:
    print(i, plant[i]/count[i])

# DISPLAYING MACHINES REQUIRING PREVENTIVE MAINTENANCE
for i in arr:
    if i['Downtime']>50:
        print(i['Machine ID'])

# SORTING MACHINES BY EFFICIENCY
arr.sort(key=lambda x: x['Efficiency'], reverse=True)
print('\n Machine Ranking: ')
rank=1
for i in arr:
    print(rank, i['Machine ID'], i['Efficiency'])
    rank=rank+1

# Generate Maintenance Report
file=open('maintenance_report.txt', 'w')
for i in arr:
    file.write(i['Machine ID'] + ' ' + str(i['Maintenance Cost']) + '\n')
file.close()

# SAVING REPORT TO FILE
print('\n Report Saved')

# READING THE REPORT
file=open('maintenance_report.txt', 'r')
print('\n', file.read())
file.close()
