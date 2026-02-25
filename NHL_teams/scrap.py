from bs4 import BeautifulSoup
import os
import pandas as pd

# Collect rows
d = {'sname':[], 'year':[], 'wins':[], 'losses':[], 'points':[], 'pct':[], 'gf':[], 'ga':[], 'diff':[]}

# Resolve data directory relative to this script so the script
# works no matter what the current working directory is.
data_dir = os.path.join(os.path.dirname(__file__), 'data')

for file in os.listdir(data_dir):
    # only process HTML files
    if not file.lower().endswith('.html'):
        continue
    file_path = os.path.join(data_dir, file)
    try:
        with open(file_path, encoding='utf-8') as f:
            html_doc = f.read()

        soup = BeautifulSoup(html_doc, 'html.parser')

        team_elem = soup.find('td', class_='name')
        sname = team_elem.text.strip() if team_elem else ""

        year_elem = soup.find('td', class_='year')
        year = year_elem.text.strip() if year_elem else ""
    
        wins_elem = soup.find('td', class_='wins')
        wins = wins_elem.text.strip() if wins_elem else ""

        losses_elem = soup.find('td', class_='losses')
        losses = losses_elem.text.strip() if losses_elem else ""        

        points_elem = soup.find('td', class_='points')
        points = points_elem.text.strip() if points_elem else ""

        pct_elem = soup.find('td', class_=lambda x: x or 'pct text-success' in x or 'pct text-danger' in x)
        pct = pct_elem.text.strip() if pct_elem else ""

        gf_elem = soup.find('td', class_='gf')
        gf = gf_elem.text.strip() if gf_elem else ""
        
        ga_elem = soup.find('td', class_='ga')
        ga = ga_elem.text.strip() if ga_elem else ""

        diff_elem = soup.find('td', class_=lambda x: x or 'diff text-success' in x or 'diff text-danger' in x)
        diff = diff_elem.text.strip() if diff_elem else ""

        d['sname'].append(sname)
        d['year'].append(year)
        d['wins'].append(wins)
        d['losses'].append(losses)
        d['points'].append(points)
        d['pct'].append(pct)
        d['gf'].append(gf)
        d['ga'].append(ga)
        d['diff'].append(diff)
        print(f"Processed {file_path}: {sname}")
    
    except Exception as e:
        print(f"Error processing file {file_path}: {e}")

    df = pd.DataFrame(data=d)
    # write output next to this script
    out_path = os.path.join(os.path.dirname(__file__), 'nhl_teams.csv')
    df.to_csv(out_path, index=False)
    print(f"\nTotal teams processed: {len(df)} -> {out_path}")
