# Folda AI Environmental Intelligence Platform

Folda is an AI-powered environmental intelligence and circular resource matching platform for SMEs. The name comes from an Old English word for earth, land, or ground, and also suggests a folder that contains connected engines for classification, circular reuse, network data, and operations.

## Product Architecture

- **Folda**: Parent platform for SME environmental intelligence, circular resource matching, and SDG 15 reporting.
- **ReSourceIQ**: AI engine for material classification, reuse suggestions, contamination checks, and value recommendation.
- **Upura**: Circular economy engine for reuse pathways, landfill diversion, circular matching, and recovery recommendations.
- **Knode**: Network/data layer connecting SME materials, sourcing signals, recovery partners, pickup activity, and impact data.
- **Vecta**: Operational bridge for pickup coordination, partner matching, logistics status, and SME-to-partner communication.

## Current Implementation

This repository starts from the EcoBridge frontend MVP and preserves the original EcoBridge project separately. The Folda copy currently includes:

- React + Vite frontend
- Role-based onboarding for SMEs, recovery partners, and admins
- Authentication screens and protected routes
- Waste/material logging flow
- Pickup request and partner listing screens
- Messaging, notifications, history, settings, and admin dashboard surfaces
- English/Pidgin language foundation for onboarding, navigation, and settings

## Direction

Folda broadens the original concept from hospitality waste logging into an SME environmental intelligence platform. The venture goal is to help SMEs classify waste and byproducts, estimate value, find reuse or recovery partners, coordinate pickup, and report SDG 15 impact.

## Local Development

```bash
cd folda-frontend
npm install
npm run dev
```

## Git Workflow

Use feature branches and commit in small milestones:

```bash
git switch -c feat/your-feature-name
git add .
git commit -m "feat: describe the change"
git push origin feat/your-feature-name
```

Do not push directly to `main` after the remote repository is connected.
