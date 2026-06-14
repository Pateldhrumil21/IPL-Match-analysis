import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_excel(r"C:\Users\Dhrumil\OneDrive\Documents\deliveries.csv.xlsx")
print(df.head())

# Column check
df.columns = df.columns.str.strip()
print(df.columns.tolist())
                                              
#  Most run
print("\n Most run")
runs = df.groupby("batter")["batsman_runs"].sum()
print(runs.sort_values(ascending=False).head(15))

# Orange cap
print("\n orange cap")
orange_cap = df.groupby("batter")["batsman_runs"].sum()
print(orange_cap.sort_values(ascending=False).head(15))

# Most Team wise sixes
print("\n Most sixes")
sixes = df[df["batsman_runs"] == 6]
print(sixes.groupby("batter").size().sort_values(ascending=False).head(10))

# Most Team wise fours
print("\n Most four")
fours = df[df["batsman_runs"] == 4]
print(fours.groupby("batter").size().sort_values(ascending=False).head(10))

#  Team wise Total Runs
print("\n Team wise total run")
team_run = df.groupby("batting_team")["total_runs"].sum()
print(team_run.sort_values(ascending=False))

# Team wise run
print("\n Team Wise run")
team_run = df.groupby("batting_team")["batsman_runs"].sum()
print(team_run.sort_values(ascending=False))

# Boundary Hitters
print("\n Boundary Hitters")
boundary = df[(df["batsman_runs"] == 6) |
            (df["batsman_runs"] == 4)]
(boundary.groupby("batter").size().sort_values(ascending=False).head(10)) 
print(boundary)

                                                    

# Average and max runs
print("\n average and max runs")
avg_runs = np.mean(df["batsman_runs"])
max_runs = np.max(df["batsman_runs"])
print("Average",avg_runs)
print("max",max_runs)

#Average runs per over
print("\n Average run per over")
avg_runs = df["batsman_runs"].sum()
over = len(df) / 6
run_per_over = avg_runs / over
print("Average run per over =",run_per_over)

# Powerplay Analysis
print("\n Powerplay Analysis")
powerplay = df[df["over"] <=6]
(powerplay.groupby("batting_team")["batsman_runs"].sum().sort_values(ascending=False))
print(powerplay)

# Death over analysis
print("\n death over analysis")
death = df[df["over"] >= 16]
(death.groupby("batting_team")["batsman_runs"].sum().sort_values(ascending=False))
print(death)

#venue - wise highest
venue = df.groupby("match_id")["batsman_runs"].sum().sort_values(ascending=False)
print(venue)

# Strike Rate
print("\n Strike rate")
sr = (df.groupby("batter").apply(lambda x : x["batsman_runs"].sum() / len(x) * 100).sort_values(ascending=False))
print(sr.head())

# Statistical summaries[mean,mode,median,count,std,min,max,var,]
print("\n Statistical summaries")
res = df["batsman_runs"].count()
print(res)

                                        

# Top runs
print("\n top runs")
tops_runs = (df.groupby("batter")["batsman_runs"].sum().sort_values(ascending=False).head(10))
plt.figure(figsize=(10,5))
tops_runs.plot(kind="bar",color="green")
plt.title("TOP 10 Run Score In IPL")
plt.xlabel("Batter")
plt.ylabel("Runs")
plt.xticks(rotation=45)
plt.show()

#Top batsman chart
print("\n Top batsman chart")
tops_batsman = (df.groupby("batter")["batsman_runs"].sum().sort_values(ascending=False).head(10))
plt.figure(figsize=(10,5))
tops_batsman.plot(kind="bar",color="orange")
plt.title("TOP batsman Run Score In IPL")
plt.xlabel("Batter")
plt.ylabel("Runs")
plt.xticks(rotation=45)
plt.show()


# Team runs chart
print("\n Team Run chart")
team_run = (df.groupby("batting_team")["batsman_runs"].sum().sort_values(ascending=False).head(10))
plt.figure(figsize=(10,5))
team_run.plot(kind="bar",color="red")
plt.title("Team Run Score In IPL")
plt.xlabel("Batter")
plt.ylabel("Runs")
plt.xticks(rotation=45)
plt.show()


#Wicket distribution chart
print("\n Wicket distribution chart")
wickets = (df["player_dismissed"].dropna().value_counts())
print(wickets.head())



