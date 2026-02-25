from bs4 import BeautifulSoup
import os
import pandas as pd

# Updated dictionary with only the columns we want
d = {
    'Organization': [], 
    'Problem_Statement': [], 
    'PS_Number': [], 
    'Category': [], 
    'Idea_Count': [], 
    'Theme': [], 
    'Deadline': []
}

for file in os.listdir("data"):
    try:
        with open(f"data/{file}", encoding='utf-8') as f:
            html_doc = f.read()
        soup = BeautifulSoup(html_doc, 'html.parser')
        
        # Find the row first (tr)
        row = soup.find('tr', {'role': 'row'})
        if row:
            # Get all td elements within the row
            tds = row.find_all('td')
            
            if len(tds) >= 8:
                # Extract only what we need
                organization = tds[1].text.strip()
                ps_title = tds[2].find('a').text.strip() if tds[2].find('a') else tds[2].text.strip()
                category = tds[3].text.strip()
                ps_number = tds[4].text.strip()
                idea_count = tds[5].text.strip()
                theme = tds[6].text.strip()
                deadline = tds[7].text.strip()
                
                # Add to dictionary with clear column names
                d['Organization'].append(organization)
                d['Problem_Statement'].append(ps_title)
                d['PS_Number'].append(ps_number)
                d['Category'].append(category)
                d['Idea_Count'].append(idea_count)
                d['Theme'].append(theme)
                d['Deadline'].append(deadline)
                
                print(f"Processed file {file} successfully")
            else:
                print(f"Not enough cells in file {file}")
        else:
            print(f"No row found in file {file}")
            
    except Exception as e:
        print(f"Error processing file {file}: {e}")

# Create DataFrame and save to CSV
df = pd.DataFrame(data=d)
df.to_csv("sih_problems.csv", index=False)
print(f"\nTotal entries processed: {len(df)}")