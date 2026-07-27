import os
import re
import json
import joblib
import numpy as np
import pandas as pd
import sklearn
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

print(f"sklearn version: {sklearn.__version__}")

# 2.1 Load & Inspect
df = pd.read_csv('house_prices.csv')
print("--- 2.1 Load & Inspect ---")
print(f"Shape: {df.shape}")
print("Dtypes:\n", df.dtypes)
print("Missing values:\n", df.isnull().sum())
print("Columns:", df.columns.tolist())
print(df.head(2))

os.makedirs('notebooks', exist_ok=True)
os.makedirs('models', exist_ok=True)

# 2.2 EDA Plots
sns.set_theme(style="whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# We need cleaned price for EDA plot 1 & 2
def parse_amount(val):
    if pd.isna(val) or val == 'Call for Price':
        return np.nan
    val_str = str(val).strip()
    match_lac = re.search(r'([\d\.]+)\s*Lac', val_str, re.IGNORECASE)
    if match_lac:
        return float(match_lac.group(1)) * 100000
    match_cr = re.search(r'([\d\.]+)\s*Cr', val_str, re.IGNORECASE)
    if match_cr:
        return float(match_cr.group(1)) * 10000000
    return np.nan

def parse_area(val):
    if pd.isna(val):
        return np.nan
    val_str = str(val).strip()
    match = re.search(r'([\d\.]+)\s*([a-zA-Z]+)?', val_str)
    if not match:
        return np.nan
    num = float(match.group(1))
    unit = (match.group(2) or 'sqft').lower()
    if 'sqft' in unit or 'sq.ft' in unit:
        return num
    elif 'sqyrd' in unit or 'sq.yd' in unit or 'yard' in unit:
        return num * 9.0
    elif 'sqm' in unit or 'sq.m' in unit or 'meter' in unit:
        return num * 10.7639
    elif 'acre' in unit:
        return num * 43560
    elif 'marla' in unit:
        return num * 272.25
    elif 'cent' in unit:
        return num * 435.6
    return num

eda_df = df.copy()
eda_df['temp_price'] = eda_df['Amount(in rupees)'].apply(parse_amount)
eda_df['temp_area'] = eda_df['Carpet Area'].apply(parse_area)

# Plot 1: Price distribution log-scale
sns.histplot(eda_df['temp_price'].dropna(), bins=50, kde=True, ax=axes[0, 0], log_scale=True, color='teal')
axes[0, 0].set_title('Price Distribution (Log Scale)')
axes[0, 0].set_xlabel('Price in INR (Log Scale)')

# Plot 2: Price vs Carpet Area
sns.scatterplot(x='temp_area', y='temp_price', data=eda_df.dropna(subset=['temp_price', 'temp_area']), ax=axes[0, 1], alpha=0.3, color='purple')
axes[0, 1].set_title('Price vs Carpet Area')
axes[0, 1].set_xlabel('Carpet Area (sqft)')
axes[0, 1].set_ylabel('Price (INR)')
axes[0, 1].set_ylim(0, 5e8) # limit for visibility

# Plot 3: Avg price by top-15 locations
top_15_locs = eda_df.groupby('location')['temp_price'].mean().sort_values(ascending=False).head(15)
sns.barplot(x=top_15_locs.values / 1e7, y=top_15_locs.index, ax=axes[1, 0], palette='viridis')
axes[1, 0].set_title('Average Price (Crores INR) by Top 15 Locations')
axes[1, 0].set_xlabel('Avg Price (in Crores)')
axes[1, 0].set_ylabel('Location')

# Plot 4: Price by Furnishing
sns.boxplot(x='Furnishing', y=eda_df['temp_price'] / 1e7, data=eda_df, ax=axes[1, 1], palette='Set2')
axes[1, 1].set_title('Price Distribution by Furnishing Status')
axes[1, 1].set_xlabel('Furnishing')
axes[1, 1].set_ylabel('Price (in Crores)')
axes[1, 1].set_ylim(0, 10)

plt.tight_layout()
plt.savefig('notebooks/eda_plots.png')
plt.close()
print("EDA plots saved to notebooks/eda_plots.png")

# 2.3 Cleaning & Feature Engineering
print("--- 2.3 Cleaning & Feature Engineering ---")

def parse_floor(val):
    if pd.isna(val):
        return np.nan
    val_str = str(val).strip().lower()
    if 'ground' in val_str:
        return 0.0
    if 'basement' in val_str:
        return -1.0
    match = re.search(r'(-?[\d\.]+)', val_str)
    if match:
        return float(match.group(1))
    return np.nan

def parse_numeric_count(val):
    if pd.isna(val):
        return np.nan
    match = re.search(r'([\d\.]+)', str(val))
    if match:
        return float(match.group(1))
    return np.nan

df['price_clean'] = df['Amount(in rupees)'].apply(parse_amount)
df['carpet_area_sqft'] = df['Carpet Area'].apply(parse_area)
# fallback to Super Area if carpet area is missing
mask_area_missing = df['carpet_area_sqft'].isna() & df['Super Area'].notna()
df.loc[mask_area_missing, 'carpet_area_sqft'] = df.loc[mask_area_missing, 'Super Area'].apply(parse_area)

df['floor_num'] = df['Floor'].apply(parse_floor)
df['Bathroom'] = df['Bathroom'].apply(parse_numeric_count)
df['Balcony'] = df['Balcony'].apply(parse_numeric_count)

# Drop rows with missing target or area
df_clean = df.dropna(subset=['price_clean', 'carpet_area_sqft', 'location']).copy()

# Group location into top 50 + other
top_locations = df_clean['location'].value_counts().head(50).index.tolist()
df_clean['location_grouped'] = df_clean['location'].apply(lambda x: x if x in top_locations else 'other')

# Clean categorical features
for col in ['Furnishing', 'Transaction', 'Ownership', 'facing']:
    if col in df_clean.columns:
        df_clean[col] = df_clean[col].fillna('Missing').astype(str)

df_clean['furnishing'] = df_clean['Furnishing']
df_clean['transaction'] = df_clean['Transaction']
df_clean['ownership'] = df_clean['Ownership']
df_clean['facing'] = df_clean['facing']

# Feature subset
features = ['location_grouped', 'carpet_area_sqft', 'floor_num', 'Bathroom', 'Balcony', 'furnishing', 'transaction', 'ownership', 'facing']
target = 'price_clean'

model_df = df_clean[features + [target]].dropna(subset=['carpet_area_sqft']).copy()

# Outlier removal by price-per-sqft (1st to 99th percentile)
model_df['price_per_sqft'] = model_df['price_clean'] / model_df['carpet_area_sqft']
p1 = model_df['price_per_sqft'].quantile(0.01)
p99 = model_df['price_per_sqft'].quantile(0.99)
model_df = model_df[(model_df['price_per_sqft'] >= p1) & (model_df['price_per_sqft'] <= p99)].copy()

# Sample 50,000 rows for fast and robust training
if len(model_df) > 50000:
    model_df = model_df.sample(n=50000, random_state=42)

print(f"Cleaned dataset shape for modeling: {model_df.shape}")

X = model_df[features]
y = model_df[target]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

numeric_features = ['carpet_area_sqft', 'floor_num', 'Bathroom', 'Balcony']
categorical_features = ['location_grouped', 'furnishing', 'transaction', 'ownership', 'facing']

preprocessor = ColumnTransformer(
    transformers=[
        ('num', Pipeline([('imputer', SimpleImputer(strategy='median')), ('scaler', StandardScaler())]), numeric_features),
        ('cat', Pipeline([('imputer', SimpleImputer(strategy='constant', fill_value='Missing')), ('onehot', OneHotEncoder(handle_unknown='ignore', sparse_output=False))]), categorical_features)
    ]
)

# 2.4 Build Models
print("--- 2.4 Training Models ---")

# Baseline: Linear Regression
lr_pipeline = Pipeline(steps=[('preprocessor', preprocessor), ('regressor', LinearRegression())])
lr_pipeline.fit(X_train, y_train)

# RandomForestRegressor with raw target
rf_pipeline = Pipeline(steps=[('preprocessor', preprocessor), ('regressor', RandomForestRegressor(n_estimators=50, max_depth=20, random_state=42, n_jobs=-1))])
rf_pipeline.fit(X_train, y_train)

# RandomForestRegressor with log1p target
y_train_log = np.log1p(y_train)
rf_log_pipeline = Pipeline(steps=[('preprocessor', preprocessor), ('regressor', RandomForestRegressor(n_estimators=50, max_depth=20, random_state=42, n_jobs=-1))])
rf_log_pipeline.fit(X_train, y_train_log)

# 2.5 Evaluation
print("--- 2.5 Evaluation ---")

def evaluate_model(model, X_t, y_t, is_log=False):
    preds_log = model.predict(X_t)
    if is_log:
        preds = np.expm1(preds_log)
    else:
        preds = preds_log
    mae = mean_absolute_error(y_t, preds)
    rmse = np.sqrt(mean_squared_error(y_t, preds))
    r2 = r2_score(y_t, preds)
    return mae, rmse, r2, preds

lr_mae, lr_rmse, lr_r2, lr_preds = evaluate_model(lr_pipeline, X_test, y_test)
rf_mae, rf_rmse, rf_r2, rf_preds = evaluate_model(rf_pipeline, X_test, y_test)
rf_log_mae, rf_log_rmse, rf_log_r2, rf_log_preds = evaluate_model(rf_log_pipeline, X_test, y_test, is_log=True)

metrics_df = pd.DataFrame({
    'Model': ['Linear Regression', 'RandomForest (Raw)', 'RandomForest (Log1p)'],
    'MAE': [lr_mae, rf_mae, rf_log_mae],
    'RMSE': [lr_rmse, rf_rmse, rf_log_rmse],
    'R2': [lr_r2, rf_r2, rf_log_r2]
})
print(metrics_df)

# Bonus: 5-fold cross_val_score on train set (using R2)
cv_scores = cross_val_score(rf_log_pipeline, X_train.sample(5000, random_state=42), y_train.sample(5000, random_state=42), cv=5, scoring='r2', n_jobs=-1)
print(f"5-Fold CV R2 scores (RandomForest Log1p subset): {cv_scores}, Mean: {cv_scores.mean():.4f}")

# Plot predicted vs actual for winning model (RandomForest Log1p)
plt.figure(figsize=(8, 6))
plt.scatter(y_test / 1e5, rf_log_preds / 1e5, alpha=0.3, color='blue')
plt.plot([y_test.min()/1e5, y_test.max()/1e5], [y_test.min()/1e5, y_test.max()/1e5], 'r--', lw=2)
plt.xlabel('Actual Price (Lakhs)')
plt.ylabel('Predicted Price (Lakhs)')
plt.title('Predicted vs Actual House Prices (Random Forest Log1p)')
plt.savefig('notebooks/pred_vs_actual.png')
plt.close()

# 2.6 Export artifacts
winning_pipeline = rf_log_pipeline
joblib.dump(winning_pipeline, 'models/house_price.pkl')
print("Winning pipeline saved to models/house_price.pkl")

# Save sorted list of grouped locations
sorted_locations = sorted([loc for loc in top_locations if loc != 'other']) + ['other']
with open('models/locations.json', 'w') as f:
    json.dump(sorted_locations, f, indent=2)
print("Locations saved to models/locations.json")
