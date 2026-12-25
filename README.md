# 🎬 Video Orchestrator Agent

Agent d'orchestration vidéo autonome pour la génération de capsules verticales (9:16, 20s, Meilleure qualité).

## 🚀 Fonctionnalités
- **Storyboard JSON structuré** (4 scènes de 5s avec continuité visuelle).
- **Prompts optimisés** pour Wan 2.1 / LTX-Video.
- **Synthèse vocale et normalisation EBU R128** (`loudnorm=I=-16:TP=-1.5:LRA=11`).
- **Assemblage Fan-In automatique** via FFmpeg (`xfade`, normalisation 30fps yuv420p).
- **Automatisation CI/CD** via GitHub Actions (`workflow_dispatch`).

## 🛠️ Utilisation locale
```bash
pip install requests
python orchestrate.py
```
