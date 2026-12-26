players = [
    {
        "name": "Pedri",
        "goals": 5,
        "assists": 7,
        "minutes": 2240
    },
    {
        "name": "Bellingham",
        "goals": 15,
        "assists": 8,
        "minutes": 2520
    },
    {
        "name": "Musiala",
        "goals": 12,
        "assists": 9,
        "minutes": 2100
    }
]

def calculate_per_90(value, minutes):
    return (value / minutes) * 90 if minutes > 0 else 0

for player in players:
    player["goals_per_90"] = calculate_per_90(player["goals"], player["minutes"])
    player["assists_per_90"] = calculate_per_90(player["assists"], player["minutes"])


    print(player["name"])
    print(f"Goals per 90: {player['goals_per_90']:.2f}")
    print(f"Assists per 90: {player['assists_per_90']:.2f}")