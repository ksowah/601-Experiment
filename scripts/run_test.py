import speedtest
import time
import csv
from datetime import datetime
import os

def run_network_test(connection_type, test_number):
    """
    Run a single network performance test
    
    Args:
        connection_type: 'VPN' or 'Non-VPN'
        test_number: Integer test ID
    
    Returns:
        Dictionary with test results
    """
    print(f"\n{'='*50}")
    print(f"Running Test #{test_number} - {connection_type}")
    print(f"{'='*50}")
    
    try:
        # Initialize speedtest
        print("🔍 Finding best server...")
        st = speedtest.Speedtest()
        st.get_best_server()
        
        # Run download test
        print("⬇️  Testing download speed...")
        download_speed = st.download() / 1_000_000  # Convert to Mbps
        
        # Run upload test
        print("⬆️  Testing upload speed...")
        upload_speed = st.upload() / 1_000_000  # Convert to Mbps
        
        # Get ping
        print("📡 Testing latency...")
        ping = st.results.ping
        
        # Compile results
        results = {
            'test_number': test_number,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'connection_type': connection_type,
            'download_mbps': round(download_speed, 2),
            'upload_mbps': round(upload_speed, 2),
            'ping_ms': round(ping, 2),
            'server_location': st.results.server['name']
        }
        
        # Print results
        print(f"\n✅ Test Complete!")
        print(f"   Download: {results['download_mbps']} Mbps")
        print(f"   Upload: {results['upload_mbps']} Mbps")
        print(f"   Ping: {results['ping_ms']} ms")
        print(f"   Server: {results['server_location']}")
        
        return results
        
    except Exception as e:
        print(f"❌ Error during test: {e}")
        return None

def save_to_csv(results, filename='../data/test_results.csv'):
    """
    Save test results to CSV file
    """
    file_exists = os.path.isfile(filename)
    
    with open(filename, 'a', newline='') as csvfile:
        fieldnames = ['test_number', 'timestamp', 'connection_type', 
                     'download_mbps', 'upload_mbps', 'ping_ms', 'server_location']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        if not file_exists:
            writer.writeheader()
        
        writer.writerow(results)
    
    print(f"💾 Results saved to {filename}")

def main():
    """
    Main function to run tests
    """
    print("\n" + "="*60)
    print("   NETWORK PERFORMANCE TESTING TOOL")
    print("="*60)
    
    # Get test parameters from user
    test_number = int(input("\n📝 Enter test number (1-30): "))
    
    print("\n📶 Select connection type:")
    print("  1. Non-VPN")
    print("  2. VPN")
    connection_choice = input("Enter choice (1 or 2): ")
    
    connection_type = "Non-VPN" if connection_choice == "1" else "VPN"
    
    # Confirm setup
    print(f"\n⚙️  Test Configuration:")
    print(f"   Test Number: {test_number}")
    print(f"   Connection: {connection_type}")
    
    if connection_type == "VPN":
        input("\n⚠️  Make sure VPN is CONNECTED, then press Enter...")
    else:
        input("\n⚠️  Make sure VPN is DISCONNECTED, then press Enter...")
    
    # Run the test
    results = run_network_test(connection_type, test_number)
    
    if results:
        # Save results
        save_to_csv(results)
        print("\n✨ Test completed successfully!")
    else:
        print("\n❌ Test failed. Please try again.")
    
    # Ask if user wants to run another test
    another = input("\n🔄 Run another test? (y/n): ")
    if another.lower() == 'y':
        main()
    else:
        print("\n👋 Goodbye! Check your data folder for results.")

if __name__ == "__main__":
    main()