import os
import json
import random
import shutil
from datetime import datetime
import sys

def get_terminal_width():
    return shutil.get_terminal_size().columns

# Cosmetic settings
charwidth = get_terminal_width()
equalsize = (charwidth - 16) // 2 - 1
# These are changed dynamically
tbl_id_len = 5
tbl_name_len = 20
tbl_comm_len = 30

def print_header(title):
    print(f"{'-' * equalsize}{title}{'-' * equalsize}")

# Get a list of games that have draft configs
games = []
k = 1
draft_configs_path = os.path.join(".", "DraftConfigs")

if not os.path.exists(draft_configs_path):
    print(f"Error: Directory '{draft_configs_path}' not found.")
    sys.exit(1)

for game_dir in os.listdir(draft_configs_path):
    game_path = os.path.join(draft_configs_path, game_dir)
    if os.path.isdir(game_path):
        required_files = [
            os.path.join(game_path, "draftees.json"),
            os.path.join(game_path, "pools.json"),
            os.path.join(game_path, "drafts.json")
        ]
        if all(os.path.isfile(f) for f in required_files):
            games.append({
                "id": k,
                "name": game_dir
            })
            if len(str(game_dir)) > tbl_name_len:
                tbl_name_len = 1+len(str(game_dir))
            k += 1

# Prompt for game selection
print_header("Available Games")
print(f"{'ID':<{tbl_id_len}}{'Name':<{tbl_name_len}}")
for game in games:
    print(f"{game['id']:<{tbl_id_len}}{game['name']:<{tbl_name_len}}")

selected_game_id = -1
while True:
    try:
        selected_game_id = int(input("Enter game id: "))
        if any(game["id"] == selected_game_id for game in games):
            break
        print("Invalid game ID. Please try again.")
    except ValueError:
        print("Please enter a valid number.")

selected_game = next(game for game in games if game["id"] == selected_game_id)

# Read configs
game_path = os.path.join(draft_configs_path, selected_game["name"])
with open(os.path.join(game_path, "draftees.json"), 'r', encoding='utf-8') as f:
    draftees = json.load(f)
with open(os.path.join(game_path, "pools.json"), 'r', encoding='utf-8') as f:
    pools = json.load(f)
with open(os.path.join(game_path, "drafts.json"), 'r', encoding='utf-8') as f:
    drafts = json.load(f)

# List drafts
tbl_id_len = 5
tbl_name_len = 20
tbl_comm_len = 30
for draft in drafts["drafts"]:
    if len(str(draft['id'])) > tbl_id_len:
        tbl_id_len = 1+len(str(draft['id']))
    if len(str(draft['name'])) > tbl_name_len:
        tbl_name_len = 1+len(str(draft['name']))
    if len(str(draft['comment'])) > tbl_comm_len:
        tbl_comm_len = 1+len(str(draft['comment']))    
print_header("Available drafts")
print(f"{'ID':<{tbl_id_len}}{'Name':<{tbl_name_len}}{'Comment':<{tbl_comm_len}}")
for draft in drafts["drafts"]:
    print(f"{draft['id']:<{tbl_id_len}}{draft.get('name', ''):<{tbl_name_len}}{draft.get('comment', ''):<{tbl_comm_len}}")

# Prompt for draft selection
draft_ids = [str(draft["id"]) for draft in drafts["drafts"]]
selected_draft_id = -1
while True:
    selected_draft_id = input("Enter a draft id: ")
    if selected_draft_id in draft_ids:
        break
    print("Invalid draft ID. Please try again.")

selected_draft = next(draft for draft in drafts["drafts"] if str(draft["id"]) == selected_draft_id)

# Print selected draft
print_header("Selected draft")
print(f"{'ID':<{tbl_id_len}}{'Name':<{tbl_name_len}}{'Comment':<{tbl_comm_len}}")
print(f"{selected_draft['id']:<{tbl_id_len}}{selected_draft.get('name', ''):<{tbl_name_len}}{selected_draft.get('comment', ''):<{tbl_comm_len}}")

# Start drafting process
print_header("Begin drafting")
print(f"Draft contains {len(selected_draft['pools'])} pool(s)")
input("Press Enter to begin or CTRL+C to abort")

# Settings for CSV dump
timestamp = datetime.now().strftime("%Y-%m-%dT%H-%M-%S")
safe_draft_name = "".join(c if c.isalnum() or c in " -_." else "-" for c in selected_draft.get("name", ""))
draft_path = os.path.join(".", "Drafts", f"{selected_game['name']}_{safe_draft_name}_{timestamp}")

os.makedirs(draft_path, exist_ok=True)

# Process pools in the draft
tbl_id_len = 5
tbl_name_len = 20
tbl_comm_len = 30
for pool_info in selected_draft["pools"]:
    pool = next(p for p in pools["pools"] if p["id"] == pool_info['pool_id'])
    if len(str(pool['id'])) > tbl_id_len:
        tbl_id_len = 1+len(str(pool['id']))
    if len(str(pool['name'])) > tbl_name_len:
        tbl_name_len = 1+len(str(pool['name']))
    if len(str(pool['comment'])) > tbl_comm_len:
        tbl_comm_len = 1+len(str(pool['comment']))

for pool_info in selected_draft["pools"]:
    print_header("Processing pool")
    pool_id = pool_info["pool_id"]
    pool = next(p for p in pools["pools"] if p["id"] == pool_id)

    print(f"{'ID':<{tbl_id_len}}{'Name':<{tbl_name_len}}{'Comment':<{tbl_comm_len}}")
    print(f"{pool['id']:<{tbl_id_len}}{pool.get('name', ''):<{tbl_name_len}}{pool.get('comment', ''):<{tbl_comm_len}}")

    if "free_draftees" in pool_info:
        print(f"Result will include {len(pool_info['free_draftees'])} free draftee(s).")

    # Prompt for roll count
    default_count = pool_info["default_count"]
    max_count = len(pool["draftee_ids"])
    
    while True:
        roll_count_input = input(f"Enter how many items to draft (default: {default_count}, max: {max_count}): ")
        if not roll_count_input:
            roll_count = default_count
            break
        try:
            roll_count = int(roll_count_input)
            if 0 < roll_count <= max_count:
                break
            print(f"Please enter a number between 1 and {max_count}")
        except ValueError:
            print("Please enter a valid number.")

    # Do rolling
    resulting_draft = []
    
    # Process free draftees
    if "free_draftees" in pool_info:
        print("Processing free draftees...")
        for draftee_id in pool_info["free_draftees"]:
            draftee = next(d for d in draftees["draftees"] if d["id"] == draftee_id)
            new_draftee = {
                "draftee_id": draftee["id"],
                "draftee_name": draftee.get("name", ""),
                "draftee_comment": draftee.get("comment", "")
            }
            
            if "subpools" in pool_info:
                for subpool_info in pool_info["subpools"]:
                    subpool_id = subpool_info["pool_id"]
                    subpool = next(p for p in pools["pools"] if p["id"] == subpool_id)
                    shuffled_subpool = random.sample(subpool["draftee_ids"], len(subpool["draftee_ids"]))
                    
                    for j in range(subpool_info["count"]):
                        subpool_draftee = next(d for d in draftees["draftees"] if d["id"] == shuffled_subpool[j])
                        prefix = subpool.get("subpool_prefix", "")
                        new_draftee[f"{prefix}{j+1}_name"] = subpool_draftee.get("name", "")
                        new_draftee[f"{prefix}{j+1}_comment"] = subpool_draftee.get("comment", "")
            
            resulting_draft.append(new_draftee)

    # Process random pool
    print("Processing random draftees...")
    shuffled_list = random.sample(pool["draftee_ids"], len(pool["draftee_ids"]))
    
    for i in range(roll_count):
        draftee = next(d for d in draftees["draftees"] if d["id"] == shuffled_list[i])
        new_draftee = {
            "draftee_id": draftee["id"],
            "draftee_name": draftee.get("name", ""),
            "draftee_comment": draftee.get("comment", "")
        }
        
        if "subpools" in pool_info:
            for subpool_info in pool_info["subpools"]:
                subpool_id = subpool_info["pool_id"]
                subpool = next(p for p in pools["pools"] if p["id"] == subpool_id)
                shuffled_subpool = random.sample(subpool["draftee_ids"], len(subpool["draftee_ids"]))
                
                for j in range(subpool_info["count"]):
                    subpool_draftee = next(d for d in draftees["draftees"] if d["id"] == shuffled_subpool[j])
                    prefix = subpool.get("subpool_prefix", "")
                    new_draftee[f"{prefix}{j+1}_name"] = subpool_draftee.get("name", "")
                    new_draftee[f"{prefix}{j+1}_comment"] = subpool_draftee.get("comment", "")
        
        resulting_draft.append(new_draftee)

    # Output the pool
    tbl_sizes = {}
    if resulting_draft:
        for field in resulting_draft[0].keys():
            tbl_sizes[field] = 2+len(field)
        for draftee in resulting_draft:
            for field in tbl_sizes.keys():
                if len(str(draftee[field])) > tbl_sizes[field]:
                    tbl_sizes[field] = 2+len(str(draftee[field]))

    print("Draft result for current pool:")
    if resulting_draft:
        # Print header
        headers = resulting_draft[0].keys()
        line = ""
        for h in headers:
            line += f"{h:<{tbl_sizes[h]}}"
        print(line)
        # Print rows
        for row in resulting_draft:
            line = ""
            for h in headers:
                line += f"{row[h]:<{tbl_sizes[h]}}"
            print(line)

    # CSV dump
    safe_pool_name = "".join(c if c.isalnum() or c in " -_." else "-" for c in pool.get("name", ""))
    csv_path = os.path.join(draft_path, f"{safe_pool_name}.csv")
    print(f"Writing CSV: {csv_path}")
    
    if resulting_draft:
        with open(csv_path, 'w', encoding='utf-8') as f:
            # Write header
            headers = resulting_draft[0].keys()
            f.write(",".join(headers) + "\n")
            # Write rows
            for row in resulting_draft:
                f.write(",".join(f'"{str(row.get(h, ""))}"' for h in headers) + "\n")

print_header("Draft Complete")
input("Press Enter to exit")