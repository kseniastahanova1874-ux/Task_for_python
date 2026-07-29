#Here's the translation into English:
#**Title: "Game Server Log Analysis"**
#**Background:**
#You have a file called `game.log` with records of player actions. You need to find the most active player over the last hour and display their statistics.
#**Log format:**
#[2026-07-30 14:23:45] PLAYER_JOIN | user123
#[2026-07-30 14:25:12] PLAYER_JOIN | user456
#[2026-07-30 14:30:01] KILL | user123 | user456
#[2026-07-30 14:35:22] PLAYER_LEAVE | user456
#[2026-07-30 14:40:55] KILL | user123 | user789
#[2026-07-30 14:45:33] PLAYER_JOIN | user789
#[2026-07-30 14:50:11] KILL | user789 | user123
#**What needs to be done:**
#1. Read the `game.log` file
#2. Take only records from the last hour (from the current time)
#3. For each player, count:
#   - number of joins (`PLAYER_JOIN`)
#   - number of leaves (`PLAYER_LEAVE`)
#   - number of kills (`KILL` as the first player)
#   - number of deaths (`KILL` as the second player)
#4. Find the player with the maximum total number of actions over the last hour
#5. Display their username and statistics in a nice format

import datetime
from collections import defaultdict

def parse_log_line(line):
    parts = line.strip().split(' | ')
    time_str = parts[0][1:-1]
    time = datetime.datetime.strptime(time_str, "%Y-%m-%d %H:%M:%S")
    
    if ' | ' in parts[1]:
        event_type, players = parts[1].split(' | ', 1)
        players = players.split(' | ')
    else:
        event_type = parts[1]
        players = []
    
    return time, event_type, players

def analyze_log(filename):
    now = datetime.datetime.now()
    one_hour_ago = now - datetime.timedelta(hours=1)
    
    stats = defaultdict(lambda: {
        'joins': 0,
        'leaves': 0,
        'kills': 0,
        'deaths': 0,
        'total_actions': 0
    })
    
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            if not line.strip():
                continue
                
            time, event_type, players = parse_log_line(line)
            
            if time < one_hour_ago:
                continue
            
            if event_type == 'PLAYER_JOIN':
                player = players[0]
                stats[player]['joins'] += 1
                stats[player]['total_actions'] += 1
                
            elif event_type == 'PLAYER_LEAVE':
                player = players[0]
                stats[player]['leaves'] += 1
                stats[player]['total_actions'] += 1
                
            elif event_type == 'KILL':
                killer, victim = players[0], players[1]
                stats[killer]['kills'] += 1
                stats[killer]['total_actions'] += 1
                stats[victim]['deaths'] += 1
                stats[victim]['total_actions'] += 1
    
    if not stats:
        return None
    
    most_active = max(stats.items(), key=lambda x: x[1]['total_actions'])
    return most_active

def print_stats(player, data):
    print(f"🏆 Most active player: {player}")
    print("=" * 40)
    print(f"📥 Joins:            {data['joins']}")
    print(f"📤 Leaves:           {data['leaves']}")
    print(f"⚔️  Kills:            {data['kills']}")
    print(f"💀 Deaths:           {data['deaths']}")
    print(f"📊 Total actions:    {data['total_actions']}")
    print("=" * 40)

if __name__ == "__main__":
    with open('game.log', 'w') as f:
        f.write("""[2026-07-30 14:23:45] PLAYER_JOIN | user123
[2026-07-30 14:25:12] PLAYER_JOIN | user456
[2026-07-30 14:30:01] KILL | user123 | user456
[2026-07-30 14:35:22] PLAYER_LEAVE | user456
[2026-07-30 14:40:55] KILL | user123 | user789
[2026-07-30 14:45:33] PLAYER_JOIN | user789
[2026-07-30 14:50:11] KILL | user789 | user123
""")
    
    result = analyze_log('game.log')
    if result:
        player, data = result
        print_stats(player, data)
    else:
        print("No records in the last hour")