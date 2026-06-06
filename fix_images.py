"""
Run this script ONCE to update restaurant images in MongoDB.
Usage: python fix_images.py
"""
from pymongo import MongoClient

MONGO_URI = 'mongodb://localhost:27017/'
DB_NAME = 'zaqa_db'

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
restaurants_col = db['restaurants']

image_map = {
    'Kesar Da Dhaba':        'https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=600&q=80',
    'Brothers Dhaba':        'https://images.unsplash.com/photo-1552566626-52f8b828329b?w=600&q=80',
    'Surjit Food Plaza':     'https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=600&q=80',
    'Bharawan Da Dhaba':     'https://images.unsplash.com/photo-1537047902294-62a40c20a6ae?w=600&q=80',
    'Beera Chicken Corner':  'https://images.unsplash.com/photo-1598514982901-8d0df55ad5dd?w=600&q=80',
    'Crystal Restaurant':    'https://images.unsplash.com/photo-1414235077428-338989a2e8c0?w=600&q=80',
    'Amritsari Kulcha Wala': 'https://images.unsplash.com/photo-1565557623262-b51c2513a641?w=600&q=80',
    'Gurdas Ram Jalebi':     'https://images.unsplash.com/photo-1571167530149-c1105da4c2a8?w=600&q=80',
    'Pind Balluchi':         'https://images.unsplash.com/photo-1424847651672-bf20a4b0982b?w=600&q=80',
    'Ahuja Milk Bhandar':    'https://images.unsplash.com/photo-1550583724-b2692b85b150?w=600&q=80',
    'Bade Bhaiye Da Dhaba':  'https://images.unsplash.com/photo-1466978913421-dad2ebd01d17?w=600&q=80',
    'Moti Mahal':            'https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=600&q=80',
    'Pizza Hub Amritsar':    'https://images.unsplash.com/photo-1604068549290-dea0e4a305ca?w=600&q=80',
    'Burger King':           'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=600&q=80',
    'Dominos Pizza':         'https://images.unsplash.com/photo-1628840042765-356cda07504e?w=600&q=80',
    'KFC Amritsar':          'https://images.unsplash.com/photo-1562967916-eb82221dfb92?w=600&q=80',
    'Cafe Coffee Day':       'https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?w=600&q=80',
    'Subway Amritsar':       'https://images.unsplash.com/photo-1528735602780-2552fd46c7af?w=600&q=80',
    'Punjabi Rasoi':         'https://images.unsplash.com/photo-1455619452474-d2be8b1e70cd?w=600&q=80',
    'Gopal Sweets':          'https://images.unsplash.com/photo-1548365328-8c6db3220e4c?w=600&q=80',
    'Sindhi Sweets':         'https://images.unsplash.com/photo-1560717845-968823efbee1?w=600&q=80',
    'Bikanervala':           'https://images.unsplash.com/photo-1601050690597-df0568f70950?w=600&q=80',
    'Amritsar Haveli':       'https://images.unsplash.com/photo-1590846406792-0adc7f938f1d?w=600&q=80',
    'Chhota Mota Dhaba':     'https://images.unsplash.com/photo-1567521464027-f127ff144326?w=600&q=80',
    'Lal Sweets':            'https://images.unsplash.com/photo-1548365328-8c6db3220e4c?w=600&q=80',
}

updated = 0
for name, img_url in image_map.items():
    result = restaurants_col.update_many(
        {'name': name},
        {'$set': {'image_url': img_url}}
    )
    if result.modified_count > 0:
        print(f"✅ Updated: {name}")
        updated += result.modified_count

print(f"\n✅ Done! Updated {updated} restaurants.")
client.close()
