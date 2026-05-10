# Ops-Pulse: Database Health Monitor

A lightweight, intermediate-level TechOps monitoring tool designed to track the health and performance of MySQL/PostgreSQL instances. This tool is built for reliability and ease of integration into existing enterprise environments.

## Features
- **Health Check**: Validates database connectivity and uptime.
- **Connection Tracking**: Monitors active threads and connections.
- **System Metrics**: Monitors disk usage and system load to prevent database degradation.
- **Alerting Ready**: Modular design allowing easy integration with Telegram, Slack, or Email notifications.

## Requirements
- Python 3.x
- `mysql-connector-python` or `psycopg2`

## Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Configure your database credentials in `monitor.py`.
4. Run the script:
   ```bash
   python monitor.py
   ```

## Usage
This script is intended to be run as a cron job every 5-15 minutes to ensure continuous monitoring of mission-critical databases.

```bash
*/15 * * * * /usr/bin/python3 /path/to/ops-pulse/monitor.py >> /var/log/ops-pulse.log 2>&1
```

## License
MIT
