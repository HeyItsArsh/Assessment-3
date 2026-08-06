arr=[
    {
        'Faculty ID': 'F001',
        'Faculty Name': 'Sweta Bhattacharya',
        'Department': 'MIS',
        'Publications': 40,
        'H-Index': 35,
        'Budget': 200000,
        'Collaboration': 80
    },
    {
        'Faculty ID': 'F002',
        'Faculty Name': 'Jothish Kumar',
        'Department': 'CSE',
        'Publications': 20,
        'H-Index': 10,
        'Budget': 80000,
        'Collaboration': 70
    },
    {
        'Faculty ID': 'F003',
        'Faculty Name': 'Asha N',
        'Department': 'MIS',
        'Publications': 40,
        'H-Index': 20,
        'Budget': 100000,
        'Collaboration': 75
    },
    {
        'Faculty ID': 'F004',
        'Faculty Name': 'Kamalakannan K',
        'Department': 'IT',
        'Publications': 30,
        'H-Index': 30,
        'Budget': 90000,
        'Collaboration': 80
    },
]

# CALCULATING RESEARCH SCORE
for i in arr:
    if i['Budget']<0:
        print('Invalid Budget for', i['Faculty ID'], i['Faculty Name'])
        i['Budget']=0
    i['Research Score']=(0.4*i['Publications'] + 0.3*i['H-Index'] + 0.3*i['Collaboration'])

# ALLOCATING GRANTS
for i in arr:
    if i['Research Score']>=50:
        i['Grant']=i['Budget']
    else:
        i['Grant']=0.5*i['Budget']

# DISPLAYING GRANTS ABOVE $100,000
print('Faculties with Grants Above $100,000: ')
for i in arr:
    if i['Grant']>100000:
        print(i['Faculty ID'], i['Faculty Name'], i['Grant'])

# DEPARTMENT WITH MAXIMUM FUNDING
dept={}
for i in arr:
    if i['Department'] not in dept:
        dept[i['Department']]=0
    dept[i['Department']]+=i['Grant']
max_dept=max(dept, key=dept.get)
print('\nDepartment with Maximum Funding: ', max_dept, dept[max_dept])
arr.sort(key=lambda x: x['Research Score'], reverse=True)

# RANKING FACULTY MEMBERS
print('\nRankings: ')
rank=1
for i in arr:
    print(rank, i['Faculty ID'], i['Faculty Name'], i['Research Score'])
    rank=rank+1

# AVERAGE REASEARCH SCORE
tot=0
for i in arr:
    tot=tot+i['Research Score']
print('\nAverage Research Score: ', tot/len(arr))

# IDENTIFYING TOP PERFORMER
print('\nTop Performer: ', arr[0])

# SAVING RANKINGS TO A FILE
file=open('rankings.txt', 'w')
rank=1
for i in arr:
    file.write(str(rank) + ' ' + i['Faculty Name'] + ' ' + str(i['Research Score']) + '\n')
    rank=rank+1
file.close()

# READING THE RANKINGS
file=open('rankings.txt', 'r')
print('\n', file.read())
file.close()
