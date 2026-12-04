file = open("realdeal.txt", "r")
content = file.read()
barcoders = content.split("\n")
print(barcoders)
totalCodes = []
totalLength = 0
for barcode in barcoders:
    goal = ""
    acceptable = False
    placement = 0
    questionPlace = []
    while acceptable == False:
        if len(barcode) < placement+1:
            print(f"{placement} > {len(barcode)} I guess")
            print(len(goal))
            acceptable = True
            break
        goal = goal + barcode[placement]
        placement += 1
        testPlace = 0
        #print(goal)
        if len(questionPlace) != 0:
            for i in range(len(goal)):
                if i in questionPlace:
                    print(goal)
                    goal = goal[:i] + '?' + goal[i+1:]
                    print(goal)
        #print(goal)
        print(questionPlace)
        questionPlace = []
        
        acceptable = True
        for letter in barcode:
            if testPlace > len(goal) - 1:
                testPlace = 0 
                #print(testPlace)
            #print(f"{testPlace} Second Check")
            if goal[testPlace] == letter or letter == '?':
                testPlace += 1
                #print("H")
            elif goal[testPlace] == '?':
                #print(goal)
                questionPlace.append(testPlace)
                goal = goal.replace("?", letter, 1)
                testPlace += 1
                #print(goal)
            
            else:
                acceptable = False
                break
    print(len(goal))
    totalCodes.append(goal)
    totalLength += len(goal)
print(totalCodes)
print(totalLength)

