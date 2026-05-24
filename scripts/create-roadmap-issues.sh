#!/usr/bin/env bash
set -euo pipefail
REPO="Wsh7Ash/intidhar"
gh label create "good first issue" --repo "$REPO" --color "7057ff" --description "Approachable contribution" --force
gh label create "help wanted" --repo "$REPO" --color "008672" --description "Community assistance welcome" --force
gh label create "documentation" --repo "$REPO" --color "0075ca" --description "Documentation improvements" --force
gh label create "security" --repo "$REPO" --color "d73a4a" --description "Security/privacy work" --force
gh label create "roadmap" --repo "$REPO" --color "fbca04" --description "Planned capability" --force
gh issue create --repo "Wsh7Ash/intidhar" --title "CAP adapter" --label "roadmap" --body "Scope: implement CAP adapter for Intidhar. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/intidhar" --title "LoRa simulator" --label "roadmap" --body "Scope: implement LoRa simulator for Intidhar. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/intidhar" --title "accessibility audit" --label "roadmap" --body "Scope: implement accessibility audit for Intidhar. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/intidhar" --title "local-language template review" --label "roadmap" --body "Scope: implement local-language template review for Intidhar. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/intidhar" --title "scenario Monte Carlo runner" --label "roadmap" --body "Scope: implement scenario Monte Carlo runner for Intidhar. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
