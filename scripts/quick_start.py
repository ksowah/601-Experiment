import speedtest

print("🚀 Quick Network Test")
print("=" * 40)

st = speedtest.Speedtest()
print("Finding server...")
st.get_best_server()

print("Testing download...")
download = st.download() / 1_000_000

print("Testing upload...")
upload = st.upload() / 1_000_000

print(f"\n📊 Results:")
print(f"   Download: {download:.2f} Mbps")
print(f"   Upload: {upload:.2f} Mbps")
print(f"   Ping: {st.results.ping:.2f} ms")