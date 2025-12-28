# Comparative Study: Network Performance with and without VPN

This project conducts a comparative study of network performance indicators including download speeds, upload speeds, and latency across VPN and direct internet connections. The study draws upon speed test measurements gathered from multiple server locations and connection configurations.

## Project Organization

```
/
├── README.md                    # Current document
├── data/
│   └── test_results.csv         # Unprocessed speed test measurements
├── results/
│   ├── summary_statistics.csv   # Aggregated statistical data
│   ├── summary_table.txt        # Structured comparison display
│   └── performance_analysis.png # Graphical analysis outputs
└── scripts/
    ├── analyze_data.py          # Primary data analysis and charting tool
    ├── create_table.py          # Summary table generation utility
    ├── quick_start.py           # Single speed test executor
    └── run_test.py              # Batch speed test runner
```

## Dataset Description

The study utilizes speed test measurements from 6 individual trials (3 with VPN, 3 without VPN) performed on December 24, 2025. The dataset encompasses:

- **Test Number**: Unique sequential identifier for each test
- **Timestamp**: Exact date and time when each test was performed
- **Connection Type**: Indicates whether VPN was active or inactive
- **Download Speed**: Bandwidth measurement in Mbps
- **Upload Speed**: Bandwidth measurement in Mbps
- **Ping/Latency**: Response time measurement in milliseconds
- **Server Location**: Geographic position of the testing server

### Sample Data

| test_number | timestamp           | connection_type | download_mbps | upload_mbps | ping_ms | server_location |
|-------------|---------------------|-----------------|---------------|-------------|---------|-----------------|
| 2          | 2025-12-24 10:23:51 | VPN            | 48.1         | 17.69     | 238.79 | Brooklyn, NY   |
| 1          | 2025-12-24 10:24:58 | Non-VPN        | 60.13        | 34.83     | 10.94  | Accra          |
| 1          | 2025-12-24 10:28:51 | Non-VPN        | 63.96        | 75.41     | 13.7   | Accra          |
| 24         | 2025-12-24 10:29:27 | Non-VPN        | 67.78        | 66.65     | 14.93  | Accra          |
| 24         | 2025-12-24 10:31:14 | VPN            | 27.38        | 7.92      | 238.73 | Secaucus, NJ   |
| 1          | 2025-12-24 10:31:56 | VPN            | 15.79        | 11.08     | 203.41 | New York, NY   |

## Key Findings

The analysis reveals significant performance differences between VPN and Non-VPN connections:

### Performance Comparison Table

```
================================================================================
TABLE 1: Network Performance Comparison - VPN vs Non-VPN
================================================================================

Metric                    Non-VPN              VPN                  % Change       
--------------------------------------------------------------------------------
Download Speed (Mbps)     63.96 ± 3.83      30.42 ± 16.37      -52.4%
Upload Speed (Mbps)       58.96 ± 21.35       12.23 ± 4.99       -79.3%
Latency (ms)              13.19 ± 2.04        226.98 ± 20.41        +1620.8%
--------------------------------------------------------------------------------
Note: Values shown as Mean ± Standard Deviation (n=3 per group)
```

### Summary Statistics

**Non-VPN Connection:**
- Download: 63.96 ± 3.83 Mbps (range: 60.13 - 67.78 Mbps)
- Upload: 58.96 ± 21.35 Mbps (range: 34.83 - 75.41 Mbps)
- Latency: 13.19 ± 2.04 ms (range: 10.94 - 14.93 ms)

**VPN Connection:**
- Download: 30.42 ± 16.37 Mbps (range: 15.79 - 48.1 Mbps)
- Upload: 12.23 ± 4.99 Mbps (range: 7.92 - 17.69 Mbps)
- Latency: 226.98 ± 20.41 ms (range: 203.41 - 238.79 ms)

## Visual Analysis

![Network Performance Analysis](results/performance_analysis.png)

The visualization includes:
- Bar charts comparing average download, upload speeds, and latency
- Box plot showing download speed distribution
- Clear indication of performance degradation with VPN usage

## Impact Analysis

- **Download Speed**: 52.4% reduction with VPN
- **Upload Speed**: 79.3% reduction with VPN  
- **Latency**: 1620.8% increase (16x higher) with VPN

These results demonstrate that while VPNs provide security benefits, they significantly impact network performance, particularly for latency-sensitive applications.

## How to Use

### Prerequisites
- Python 3.x
- Required packages: `speedtest-cli`, `pandas`, `matplotlib`, `seaborn`

### Quick Test
Run a single speed test:
```bash
cd scripts
python quick_start.py
```

### Full Analysis
1. Run multiple tests (modify connection type between tests):
```bash
cd scripts
python run_test.py
```

2. Analyze results and generate visualizations:
```bash
python analyze_data.py
```

3. Generate summary table:
```bash
python create_table.py
```

## Files Description

- `test_results.csv`: Raw speed test data
- `summary_statistics.csv`: Grouped statistics by connection type
- `summary_table.txt`: Formatted comparison table
- `performance_analysis.png`: Generated visualization charts

## Notes

- Tests were conducted with n=3 samples per connection type
- VPN performance shows high variability (larger standard deviations)
- Latency impact is particularly pronounced with VPN usage
- Results may vary based on VPN provider, server location, and network conditions</content>
<parameter name="filePath">/Users/kelvin/personal/workspace/601-experiment/README.md
