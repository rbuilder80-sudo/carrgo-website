# Weekly Monday port-evidence refresh

Moved the VesselAPI port-evidence refresh from daily to Mondays 06:00 UTC (workflow commit 6331be4) so it fits the free quota: 34 calls per refresh, about 147/month against 150 free. Docs updated to match. No manual run: quota is exhausted until 18 Dec 2026, so the Monday 14 Dec run is expected to fail on quota and the first refresh that can complete is Monday 21 Dec 2026.
