from bs4 import BeautifulSoup
from pathlib import Path
import csv
import re

INFILE = Path("html")
OUTFILE = "superkombo.csv"

# Extrakce z jednoho souboru
def extract_accounts(file_path):
    with open(file_path, "r", encoding="utf-8") as x:
        soup = BeautifulSoup(x.read(), "html.parser")

    # Prázdný dictionary pro účty
    accounts = {}

    # Vytáhnutí usernames pomocí toho, že mají link, očištění linku, check
    for a in soup.find_all("a", href=True):
        match = re.fullmatch(r"/([A-Za-z0-9._]+)/?", a["href"].split("?")[0])

        if not match:
            continue

        username = match.group(1)

        # Check jestli je to verified account
        verified = a.find(
            "svg", attrs={"aria-label": "Ověřeno"}
        ) is not None

        # Check duplikací
        accounts[username.casefold()] = {
            "username": username,
            "verified": verified,
        }

    return list(accounts.values())


# Výběr všech souborů
all_rows = []
files = sorted(
    list(INFILE.glob("*.html"))
    + list(INFILE.glob("*.htm"))
    + list(INFILE.glob("*.txt"))
)

if not files:
    print(f"Nic jsme nenašli buckaroo {INFILE.resolve()}")

# Sběr ze všech souborů
for file_path in files:
    poslanec = file_path.stem

    try:
        accounts = extract_accounts(file_path)

        for account in accounts:
            all_rows.append({
                "poslanec": poslanec,
                "sleduje": account["username"],
                "verified": account["verified"],
            })

        print(f"{file_path.name}: {len(accounts)} účtů extrahováno")

    except (OSError, UnicodeError) as error:
        print(f"Nedokázal jsem přečíst {file_path.name}: {error}")


# Zápis do CSV
with open(OUTFILE, "w", newline="", encoding="utf-8-sig") as f:
    fieldnames = [
        "poslanec",
        "sleduje",
        "verified",
    ]

    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(all_rows)

print(f"\nCelkově: {len(all_rows)}")
print(f"Uloženo jako {OUTFILE}, dobrá práce :)")