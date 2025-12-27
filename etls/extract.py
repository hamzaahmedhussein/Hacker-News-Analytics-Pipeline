import asyncio
import aiohttp
import pandas as pd
from io import BytesIO
from datetime import datetime
from .aws_helper import upload_to_s3

BASE_URL = "https://hacker-news.firebaseio.com/v0"

async def fetch_item(session, item_id):
    try:
        async with session.get(f"{BASE_URL}/item/{item_id}.json") as response:
            if response.status == 200: return await response.json()
    except:
        return None
    return None

async def fetch_user(session, username):
    try:
        async with session.get(f"{BASE_URL}/user/{username}.json") as response:
            if response.status == 200: return await response.json()
    except:
        return None
    return None

async def fetch_comments(session, comment_ids, story_id):
    comments = []
    if not comment_ids: return comments
    
    tasks = [fetch_item(session, cid) for cid in comment_ids]
    results = await asyncio.gather(*tasks)
    
    for item in results:
        if item and not item.get('deleted'):
            text_content = item.get('text', '')
            comments.append({
                'id': item.get('id'),
                'story_id': story_id,
                'text': text_content,
                'author': item.get('by', 'unknown'),
                'time': item.get('time', 0)
            })
            if 'kids' in item:
                comments.extend(await fetch_comments(session, item['kids'], story_id))
    return comments

async def run_extraction(story_type='topstories', limit=30):
    async with aiohttp.ClientSession() as session:
        print(f"Fetching {story_type}...")
        async with session.get(f"{BASE_URL}/{story_type}.json") as resp:
            ids = await resp.json()
            ids = ids[:limit]
        
        tasks = [fetch_item(session, i) for i in ids]
        stories = await asyncio.gather(*tasks)
        
        stories_data = []
        all_comments = []
        
        for s in stories:
            if s:
                stories_data.append({
                    'id': s.get('id'), 'title': s.get('title'),
                    'score': s.get('score'), 'url': s.get('url'),
                    'author': s.get('by'), 'time': s.get('time', 0)
                })
                if 'kids' in s:
                    all_comments.extend(await fetch_comments(session, s['kids'], s['id']))
        
        unique_authors = list(set(
            [s['author'] for s in stories_data if s.get('author')] + 
            [c['author'] for c in all_comments if c.get('author')]
        ))
        
        print(f"Fetching {len(unique_authors)} user profiles...")
        user_tasks = [fetch_user(session, u) for u in unique_authors]
        users = await asyncio.gather(*user_tasks)
        
        users_data = []
        for u in users:
            if u:
                users_data.append({
                    'id': u.get('id'),
                    'karma': u.get('karma', 0),
                    'created': u.get('created', 0)
                })

        return pd.DataFrame(stories_data), pd.DataFrame(all_comments), pd.DataFrame(users_data)

def pipeline_runner():
    print("Starting Extraction...")
    df_stories, df_comments, df_users = asyncio.run(run_extraction(limit=50))
    
    story_buffer = BytesIO()
    comment_buffer = BytesIO()
    user_buffer = BytesIO()
    
    df_stories.to_parquet(story_buffer, index=False)
    df_comments.to_parquet(comment_buffer, index=False)
    df_users.to_parquet(user_buffer, index=False)
    
    date_str = datetime.now().strftime("%Y-%m-%d")
    upload_to_s3(story_buffer, f"stories/stories_{date_str}.parquet")
    upload_to_s3(comment_buffer, f"comments/comments_{date_str}.parquet")
    upload_to_s3(user_buffer, f"users/users_{date_str}.parquet")
    
    print("Pipeline Complete!")