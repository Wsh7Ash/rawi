# Publishing

If publication is blocked, run:

```bash
cd "F:\prjs\Projects\projects9\Wsh7Ash-labs\rawi"
git add .
git commit -m "feat: initialize Rawi creator-owned media hosting MVP"
gh repo create "Wsh7Ash/rawi" --public --source=. --remote=origin --push --description "Creator-controlled podcast publishing, discovery, and cooperative governance platform."
./scripts/create-roadmap-issues.sh
```
