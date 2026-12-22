import os
import datetime

# Change this to your folder path
folder_path = '.'

for filename in os.listdir(folder_path):
    if filename.endswith('.md'):
        filepath = os.path.join(folder_path, filename)
        
        # Get modification time
        mtime = os.path.getmtime(filepath)
        date_prefix = datetime.datetime.fromtimestamp(mtime).strftime('%Y-%m-%d')
        
        # Create new name and rename
        new_name = f"{date_prefix}_{filename}"
        os.rename(filepath, os.path.join(folder_path, new_name))
