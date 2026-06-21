import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

random.seed(42)
np.random.seed(42)

# --- Config ---
NUM_USERS = 5000
START_DATE = datetime(2024, 1, 1)
END_DATE = datetime(2024, 12, 31)

CHANNELS = ['organic', 'paid', 'email', 'social']
CHANNEL_WEIGHTS = [0.35, 0.30, 0.20, 0.15]

STAGES = ['visit', 'product_view', 'add_to_cart', 'checkout', 'purchase']

# Drop-off rates at each stage (what % continue to next stage)
CONVERSION_RATES = {
    'visit':        1.00,
    'product_view': 0.65,
    'add_to_cart':  0.40,
    'checkout':     0.25,
    'purchase':     0.18,
}

DEVICES = ['desktop', 'mobile', 'tablet']
DEVICE_WEIGHTS = [0.50, 0.38, 0.12]

CATEGORIES = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Beauty']

records = []

for user_id in range(1, NUM_USERS + 1):
    channel = np.random.choice(CHANNELS, p=CHANNEL_WEIGHTS)
    device = np.random.choice(DEVICES, p=DEVICE_WEIGHTS)
    category = np.random.choice(CATEGORIES)

    # Random visit date
    visit_date = START_DATE + timedelta(days=random.randint(0, 364))

    for i, stage in enumerate(STAGES):
        rate = CONVERSION_RATES[stage]
        if random.random() > rate:
            break  # user drops off here

        event_time = visit_date + timedelta(
            hours=random.randint(i * 1, i * 3 + 2),
            minutes=random.randint(0, 59)
        )

        records.append({
            'user_id': f'U{user_id:05d}',
            'event': stage,
            'timestamp': event_time,
            'channel': channel,
            'device': device,
            'product_category': category,
        })

df = pd.DataFrame(records)
df = df.sort_values(['user_id', 'timestamp']).reset_index(drop=True)

df.to_csv('ecommerce_funnel_events.csv', index=False)

print(f"Dataset generated: {len(df)} rows, {df['user_id'].nunique()} unique users")
print(f"\nEvent counts:")
print(df['event'].value_counts().reindex(STAGES))
print(f"\nChannel distribution:")
print(df[df['event'] == 'visit']['channel'].value_counts())
