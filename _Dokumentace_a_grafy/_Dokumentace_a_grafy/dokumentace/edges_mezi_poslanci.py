import pandas as pd

# Přečti soubor se všemi konexemi a soubor se všemi politiky
df = pd.read_csv("superkombo.csv")
seznam = pd.read_csv("politici.csv")

# Jádro (vezmi jen ty konexe, které jsou mezi poslanci)
poslanci = set(
    seznam["Id"].dropna()
)
edges = df[
    df["poslanec"].isin(poslanci)
    &
    df["sleduje"].isin(poslanci)
].copy()

# Přejmenování pro Gephi (asi obsolete)
edges = edges.rename(columns={
    "poslanec": "Source",
    "sleduje": "Target"
})

# Export
edges.to_csv("edges_mezi_poslanci.csv", index=False, encoding="utf-8-sig")

print(f"Edges mezi poslanci: {len(edges)}")