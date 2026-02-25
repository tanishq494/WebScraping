from bs4 import BeautifulSoup
import os
import pandas as pd

d = {'Name': [], 'Title': [], 'Location': [], 'Profile_Link': []}

for file in os.listdir("data"):
    try:
        with open(f"data/{file}", encoding='utf-8') as f:
            html_doc = f.read()
        
        soup = BeautifulSoup(html_doc, 'html.parser')
        
        # Get profile link
        link_elem = soup.find('a', {'class': 'd58bca00'})
        profile_link = link_elem.get('href') if link_elem else ""

        # Get name
        name_elem = soup.find('p', class_=lambda x: x and '_95b6b2d5' in x)
        name = name_elem.find('a').text.strip() if name_elem else ""

        # Get title
        title_elem = soup.find('p', class_=lambda x: x and '_7b921f2a' in x and '_8e173b5e' in x and 'ae9342ce' not in x)
        title = title_elem.text.strip() if title_elem else ""

        # Get location
        location_elem = soup.find('p', class_=lambda x: x and '_7b921f2a' in x and 'ae9342ce' in x)
        location = location_elem.text.strip() if location_elem else ""

        d['Name'].append(name)
        d['Title'].append(title)
        d['Location'].append(location)
        d['Profile_Link'].append(profile_link)
        
        print(f"Processed {file}: {name}")
        
    except Exception as e:
        print(f"Error processing file {file}: {e}")

df = pd.DataFrame(data=d)
df.to_csv("linkedin_profiles.csv", index=False)
print(f"\nTotal profiles processed: {len(df)}")