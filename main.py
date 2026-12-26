wedstrijden = 20
doelpunten = 12
assists = 8
minuten = 1600
pogingenTotPass = 850
geslaagdePass = 731

totalGA = assists + doelpunten

goalsPerMatch = doelpunten / wedstrijden
assistsPerMatch = assists / wedstrijden

goalsper90 = (doelpunten / minuten) * 90
passAccuracy = (geslaagdePass / pogingenTotPass) * 100  

print(f"Total Goals and Assists: {totalGA}")
print(f"Goals per Match: {goalsPerMatch}")
print(f"Assists per Match: {assistsPerMatch}")
print(f"Goals per 90 Minutes: {goalsper90}")
print(f"Pass Accuracy: {passAccuracy:.2f}%")