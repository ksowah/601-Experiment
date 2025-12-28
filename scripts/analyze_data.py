import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)

# Load data
print("📂 Loading data...")
df = pd.read_csv('../data/test_results.csv')

print(f"✅ Loaded {len(df)} test results\n")

# Display first few rows
print("📋 First few rows:")
print(df.head())
print()

# Calculate summary statistics
print("📊 SUMMARY STATISTICS")
print("=" * 60)

summary = df.groupby('connection_type').agg({
    'download_mbps': ['mean', 'std', 'min', 'max', 'count'],
    'upload_mbps': ['mean', 'std', 'min', 'max'],
    'ping_ms': ['mean', 'std', 'min', 'max']
})

print(summary)
print()

# Calculate percentage changes
non_vpn = df[df['connection_type'] == 'Non-VPN']
vpn = df[df['connection_type'] == 'VPN']

download_change = ((vpn['download_mbps'].mean() - non_vpn['download_mbps'].mean()) 
                   / non_vpn['download_mbps'].mean() * 100)
upload_change = ((vpn['upload_mbps'].mean() - non_vpn['upload_mbps'].mean()) 
                 / non_vpn['upload_mbps'].mean() * 100)
ping_change = ((vpn['ping_ms'].mean() - non_vpn['ping_ms'].mean()) 
               / non_vpn['ping_ms'].mean() * 100)

print("📈 PERFORMANCE CHANGES WITH VPN")
print("=" * 60)
print(f"Download Speed: {download_change:+.1f}%")
print(f"Upload Speed: {upload_change:+.1f}%")
print(f"Latency (Ping): {ping_change:+.1f}%")
print()

# Save summary to file
summary.to_csv('../results/summary_statistics.csv')
print("💾 Summary statistics saved to results/summary_statistics.csv")

# Create visualizations
print("\n🎨 Creating visualizations...")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Network Performance: VPN vs Non-VPN Analysis', fontsize=16, fontweight='bold')

# Plot 1: Download Speed Comparison
axes[0, 0].bar(['Non-VPN', 'VPN'], 
               [non_vpn['download_mbps'].mean(), vpn['download_mbps'].mean()],
               color=['#2ecc71', '#e74c3c'],
               alpha=0.7,
               edgecolor='black')
axes[0, 0].set_ylabel('Download Speed (Mbps)', fontweight='bold')
axes[0, 0].set_title('Average Download Speed')
axes[0, 0].grid(axis='y', alpha=0.3)

# Add value labels on bars
for i, v in enumerate([non_vpn['download_mbps'].mean(), vpn['download_mbps'].mean()]):
    axes[0, 0].text(i, v + 1, f'{v:.1f}', ha='center', fontweight='bold')

# Plot 2: Upload Speed Comparison
axes[0, 1].bar(['Non-VPN', 'VPN'], 
               [non_vpn['upload_mbps'].mean(), vpn['upload_mbps'].mean()],
               color=['#2ecc71', '#e74c3c'],
               alpha=0.7,
               edgecolor='black')
axes[0, 1].set_ylabel('Upload Speed (Mbps)', fontweight='bold')
axes[0, 1].set_title('Average Upload Speed')
axes[0, 1].grid(axis='y', alpha=0.3)

# Plot 3: Latency Comparison
axes[1, 0].bar(['Non-VPN', 'VPN'], 
               [non_vpn['ping_ms'].mean(), vpn['ping_ms'].mean()],
               color=['#2ecc71', '#e74c3c'],
               alpha=0.7,
               edgecolor='black')
axes[1, 0].set_ylabel('Latency (ms)', fontweight='bold')
axes[1, 0].set_title('Average Latency (Lower is Better)')
axes[1, 0].grid(axis='y', alpha=0.3)

# Plot 4: Box plot showing distribution
df.boxplot(column='download_mbps', by='connection_type', ax=axes[1, 1])
axes[1, 1].set_xlabel('Connection Type', fontweight='bold')
axes[1, 1].set_ylabel('Download Speed (Mbps)', fontweight='bold')
axes[1, 1].set_title('Download Speed Distribution')
plt.sca(axes[1, 1])
plt.xticks([1, 2], ['Non-VPN', 'VPN'])

plt.tight_layout()
plt.savefig('../results/performance_analysis.png', dpi=300, bbox_inches='tight')
print("💾 Visualization saved to results/performance_analysis.png")

plt.show()

print("\n✨ Analysis complete!")