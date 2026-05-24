# Publishing

If publication is blocked, run:

```bash
cd "F:\prjs\Projects\projects9\Wsh7Ash-labs\intidhar"
git add .
git commit -m "feat: initialize Intidhar drill-mode early warning MVP"
gh repo create "Wsh7Ash/intidhar" --public --source=. --remote=origin --push --description "Drill-mode multi-hazard alerting, geofencing, and emergency exercise platform."
./scripts/create-roadmap-issues.sh
```
