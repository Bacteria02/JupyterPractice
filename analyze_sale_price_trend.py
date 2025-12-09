import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Read the training data
train = pd.read_csv('input/train.csv')

# Create a comprehensive analysis of Sale Price Trends
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# 1. Sale Price Trend Across Houses (by ID)
ax1 = axes[0, 0]
ax1.plot(train['Id'], train['SalePrice'], linewidth=0.8, alpha=0.7, color='steelblue')
ax1.set_xlabel('House ID', fontsize=12)
ax1.set_ylabel('Sale Price ($)', fontsize=12)
ax1.set_title('Sale Price Trend Across Houses (by ID)', fontsize=14, fontweight='bold')
ax1.grid(True, alpha=0.3)
ax1.ticklabel_format(style='plain', axis='y')

# Add mean line
mean_price = train['SalePrice'].mean()
ax1.axhline(y=mean_price, color='red', linestyle='--', linewidth=2, label=f'Mean: ${mean_price:,.0f}')
ax1.legend()

# 2. Sale Price Distribution
ax2 = axes[0, 1]
ax2.hist(train['SalePrice'], bins=50, color='coral', alpha=0.7, edgecolor='black')
ax2.set_xlabel('Sale Price ($)', fontsize=12)
ax2.set_ylabel('Frequency', fontsize=12)
ax2.set_title('Sale Price Distribution', fontsize=14, fontweight='bold')
ax2.axvline(x=mean_price, color='red', linestyle='--', linewidth=2, label=f'Mean: ${mean_price:,.0f}')
ax2.axvline(x=train['SalePrice'].median(), color='green', linestyle='--', linewidth=2,
            label=f'Median: ${train["SalePrice"].median():,.0f}')
ax2.legend()
ax2.grid(True, alpha=0.3, axis='y')

# 3. Sale Price Sorted (Low to High)
ax3 = axes[1, 0]
sorted_prices = train['SalePrice'].sort_values().reset_index(drop=True)
ax3.plot(sorted_prices.index, sorted_prices, linewidth=1.2, color='green', alpha=0.8)
ax3.set_xlabel('House Rank (Sorted by Price)', fontsize=12)
ax3.set_ylabel('Sale Price ($)', fontsize=12)
ax3.set_title('Sale Price Trend (Sorted Low to High)', fontsize=14, fontweight='bold')
ax3.grid(True, alpha=0.3)
ax3.fill_between(sorted_prices.index, sorted_prices, alpha=0.3, color='green')

# 4. Box Plot with Quartile Information
ax4 = axes[1, 1]
bp = ax4.boxplot(train['SalePrice'], vert=True, patch_artist=True, widths=0.5,
                  boxprops=dict(facecolor='lightblue', color='darkblue'),
                  medianprops=dict(color='red', linewidth=2),
                  whiskerprops=dict(color='darkblue', linewidth=1.5),
                  capprops=dict(color='darkblue', linewidth=1.5))
ax4.set_ylabel('Sale Price ($)', fontsize=12)
ax4.set_title('Sale Price Box Plot & Quartile Distribution', fontsize=14, fontweight='bold')
ax4.grid(True, alpha=0.3, axis='y')

# Add statistical annotations
q1 = train['SalePrice'].quantile(0.25)
q3 = train['SalePrice'].quantile(0.75)
median = train['SalePrice'].median()
min_val = train['SalePrice'].min()
max_val = train['SalePrice'].max()

stats_text = f"Min: ${min_val:,.0f}\nQ1: ${q1:,.0f}\nMedian: ${median:,.0f}\nQ3: ${q3:,.0f}\nMax: ${max_val:,.0f}\nMean: ${mean_price:,.0f}\nStd: ${train['SalePrice'].std():,.0f}"
ax4.text(1.35, median, stats_text, fontsize=10, verticalalignment='center',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.savefig('sale_price_trend_analysis.png', dpi=300, bbox_inches='tight')
print("Graph saved as 'sale_price_trend_analysis.png'")

# Generate detailed statistical analysis
print("\n" + "="*70)
print("SALE PRICE TREND ANALYSIS - DETAILED STATISTICS")
print("="*70)

print(f"\n1. CENTRAL TENDENCY MEASURES:")
print(f"   Mean Price:        ${mean_price:,.2f}")
print(f"   Median Price:      ${median:,.2f}")
print(f"   Mode (approx):     ${train['SalePrice'].mode()[0]:,.2f}")

print(f"\n2. DISPERSION MEASURES:")
print(f"   Standard Deviation: ${train['SalePrice'].std():,.2f}")
print(f"   Variance:          ${train['SalePrice'].var():,.2f}")
print(f"   Range:             ${max_val - min_val:,.2f}")
print(f"   IQR:               ${q3 - q1:,.2f}")

print(f"\n3. DISTRIBUTION CHARACTERISTICS:")
print(f"   Minimum:           ${min_val:,.2f}")
print(f"   25th Percentile:   ${q1:,.2f}")
print(f"   50th Percentile:   ${median:,.2f}")
print(f"   75th Percentile:   ${q3:,.2f}")
print(f"   Maximum:           ${max_val:,.2f}")
print(f"   Skewness:          {train['SalePrice'].skew():.4f}")
print(f"   Kurtosis:          {train['SalePrice'].kurtosis():.4f}")

print(f"\n4. PRICE SEGMENTATION:")
low_price = train[train['SalePrice'] < q1]
mid_price = train[(train['SalePrice'] >= q1) & (train['SalePrice'] <= q3)]
high_price = train[train['SalePrice'] > q3]

print(f"   Low Price Range (<Q1):     {len(low_price)} houses ({len(low_price)/len(train)*100:.1f}%)")
print(f"   Mid Price Range (Q1-Q3):   {len(mid_price)} houses ({len(mid_price)/len(train)*100:.1f}%)")
print(f"   High Price Range (>Q3):    {len(high_price)} houses ({len(high_price)/len(train)*100:.1f}%)")

print(f"\n5. OUTLIER DETECTION (using IQR method):")
iqr = q3 - q1
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr
outliers = train[(train['SalePrice'] < lower_bound) | (train['SalePrice'] > upper_bound)]
print(f"   Lower Bound:       ${lower_bound:,.2f}")
print(f"   Upper Bound:       ${upper_bound:,.2f}")
print(f"   Number of Outliers: {len(outliers)} ({len(outliers)/len(train)*100:.1f}%)")
if len(outliers) > 0:
    print(f"   Outlier Price Range: ${outliers['SalePrice'].min():,.2f} - ${outliers['SalePrice'].max():,.2f}")

print(f"\n6. VOLATILITY ANALYSIS:")
price_changes = train['SalePrice'].diff().dropna()
print(f"   Mean Price Change:      ${price_changes.mean():,.2f}")
print(f"   Std Dev of Changes:     ${price_changes.std():,.2f}")
print(f"   Max Price Increase:     ${price_changes.max():,.2f}")
print(f"   Max Price Decrease:     ${price_changes.min():,.2f}")

print("\n" + "="*70)
print("Analysis complete!")
print("="*70)

plt.show()
