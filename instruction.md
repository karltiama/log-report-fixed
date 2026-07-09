Analyze `/app/access.log` and write a JSON summary report to `/app/report.json`.

The report must contain:
1. `total_requests` — the total number of non-empty requests in `/app/access.log`.
2. `unique_ips` — the number of distinct client IP addresses in `/app/access.log`.
3. `top_path` — the most frequently requested request path in `/app/access.log`.

Success criteria:
1. `/app/report.json` exists and is valid JSON.
2. The JSON contains `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` equals the number of non-empty lines in `/app/access.log`.
4. `unique_ips` equals the number of distinct IP addresses in `/app/access.log`.
5. `top_path` equals the most requested path in `/app/access.log`.
