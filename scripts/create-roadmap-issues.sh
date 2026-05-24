#!/usr/bin/env bash
set -euo pipefail
REPO="Wsh7Ash/rawi"
gh label create "good first issue" --repo "$REPO" --color "7057ff" --description "Approachable contribution" --force
gh label create "help wanted" --repo "$REPO" --color "008672" --description "Community assistance welcome" --force
gh label create "documentation" --repo "$REPO" --color "0075ca" --description "Documentation improvements" --force
gh label create "security" --repo "$REPO" --color "d73a4a" --description "Security/privacy work" --force
gh label create "roadmap" --repo "$REPO" --color "fbca04" --description "Planned capability" --force
gh issue create --repo "Wsh7Ash/rawi" --title "ActivityPub discovery adapter" --label "roadmap" --body "Scope: implement ActivityPub discovery adapter for Rawi. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/rawi" --title "verified RSS validator integration" --label "roadmap" --body "Scope: implement verified RSS validator integration for Rawi. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/rawi" --title "transcript adapter" --label "roadmap" --body "Scope: implement transcript adapter for Rawi. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/rawi" --title "storage pinning policy" --label "roadmap" --body "Scope: implement storage pinning policy for Rawi. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/rawi" --title "governance constitution draft" --label "roadmap" --body "Scope: implement governance constitution draft for Rawi. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
