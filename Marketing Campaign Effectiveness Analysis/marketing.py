# Marketing Campaign Analysis

import pandas as pd
df = pd.read_csv("marketing_campaign.csv")

# Conversion rate
conversion_rate = df['Converted'].mean()

print("Conversion Rate:", conversion_rate)

# Group by campaign
campaign_performance = df.groupby('Campaign')['Converted'].mean()

print(campaign_performance)

# ROI calculation
df['ROI'] = (df['Revenue'] - df['Cost']) / df['Cost']

roi_by_campaign = df.groupby('Campaign')['ROI'].mean()

print(roi_by_campaign)