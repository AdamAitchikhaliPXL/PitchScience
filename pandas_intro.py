import pandas as pd

import pandas as pd

players = {
    "name": ["Pedri", "Bellingham", "Musiala"],
    "goals": [5, 15, 12],
    "assists": [7, 8, 9],
    "minutes": [2240, 2520, 2100]
}

df = pd.DataFrame(players)

print(df)