import pandas as pd

# Load data
df = pd.read_csv('../data/test_results.csv')

# Calculate statistics
summary = df.groupby('connection_type').agg({
    'download_mbps': ['mean', 'std', 'min', 'max', 'count'],
    'upload_mbps': ['mean', 'std', 'min', 'max'],
    'ping_ms': ['mean', 'std', 'min', 'max']
}).round(2)

# Calculate percentage changes
non_vpn = df[df['connection_type'] == 'Non-VPN']
vpn = df[df['connection_type'] == 'VPN']

changes = {
    'Download': ((vpn['download_mbps'].mean() - non_vpn['download_mbps'].mean()) / non_vpn['download_mbps'].mean() * 100),
    'Upload': ((vpn['upload_mbps'].mean() - non_vpn['upload_mbps'].mean()) / non_vpn['upload_mbps'].mean() * 100),
    'Latency': ((vpn['ping_ms'].mean() - non_vpn['ping_ms'].mean()) / non_vpn['ping_ms'].mean() * 100)
}

# Create formatted table
print("\n" + "="*80)
print("TABLE 1: Network Performance Comparison - VPN vs Non-VPN")
print("="*80)
print()
print(f"{'Metric':<25} {'Non-VPN':<20} {'VPN':<20} {'% Change':<15}")
print("-"*80)
print(f"{'Download Speed (Mbps)':<25} {non_vpn['download_mbps'].mean():.2f} ± {non_vpn['download_mbps'].std():.2f}      {vpn['download_mbps'].mean():.2f} ± {vpn['download_mbps'].std():.2f}      {changes['Download']:+.1f}%")
print(f"{'Upload Speed (Mbps)':<25} {non_vpn['upload_mbps'].mean():.2f} ± {non_vpn['upload_mbps'].std():.2f}       {vpn['upload_mbps'].mean():.2f} ± {vpn['upload_mbps'].std():.2f}       {changes['Upload']:+.1f}%")
print(f"{'Latency (ms)':<25} {non_vpn['ping_ms'].mean():.2f} ± {non_vpn['ping_ms'].std():.2f}        {vpn['ping_ms'].mean():.2f} ± {vpn['ping_ms'].std():.2f}        {changes['Latency']:+.1f}%")
print("-"*80)
print(f"Note: Values shown as Mean ± Standard Deviation (n={len(non_vpn)} per group)")
print("="*80)

# Save to file
with open('../results/summary_table.txt', 'w') as f:
    f.write("="*80 + "\n")
    f.write("TABLE 1: Network Performance Comparison - VPN vs Non-VPN\n")
    f.write("="*80 + "\n\n")
    f.write(f"{'Metric':<25} {'Non-VPN':<20} {'VPN':<20} {'% Change':<15}\n")
    f.write("-"*80 + "\n")
    f.write(f"{'Download Speed (Mbps)':<25} {non_vpn['download_mbps'].mean():.2f} ± {non_vpn['download_mbps'].std():.2f}      {vpn['download_mbps'].mean():.2f} ± {vpn['download_mbps'].std():.2f}      {changes['Download']:+.1f}%\n")
    f.write(f"{'Upload Speed (Mbps)':<25} {non_vpn['upload_mbps'].mean():.2f} ± {non_vpn['upload_mbps'].std():.2f}       {vpn['upload_mbps'].mean():.2f} ± {vpn['upload_mbps'].std():.2f}       {changes['Upload']:+.1f}%\n")
    f.write(f"{'Latency (ms)':<25} {non_vpn['ping_ms'].mean():.2f} ± {non_vpn['ping_ms'].std():.2f}        {vpn['ping_ms'].mean():.2f} ± {vpn['ping_ms'].std():.2f}        {changes['Latency']:+.1f}%\n")
    f.write("-"*80 + "\n")
    f.write(f"Note: Values shown as Mean ± Standard Deviation (n={len(non_vpn)} per group)\n")

print("\n💾 Table saved to results/summary_table.txt")