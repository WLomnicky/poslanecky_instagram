import pandas as pd

# Načti soubor
df = pd.read_csv("superkombo.csv")
poslanci = set(df["poslanec"].dropna())

df = df[~df["sleduje"].isin(poslanci)]

# Spočítej, kolik poslanců sleduje jaký účet, udělej ranking
popular_accounts = (
    df.dropna(subset=["poslanec", "sleduje"])
      .groupby("sleduje")
      .agg(
          celkove_sleduje=("poslanec", "nunique"),
          verified=("verified", "max")
      )
      .reset_index()
      .sort_values("celkove_sleduje", ascending=False)
)

# Uložení seznamu
popular_accounts.to_csv(
    "popularita.csv",
    index=False,
    encoding="utf-8-sig"
)

print(popular_accounts.head(10).to_string(index=False))