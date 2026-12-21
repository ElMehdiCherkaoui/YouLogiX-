# YouExpress API

API REST modulaire de gestion logistique et de suivi de colis développée avec **FastAPI**, **SQLAlchemy 2**, **PostgreSQL 16**, **Alembic** et un assistant IA intégré via **httpx**.

## Architecture

Architecture monolithique modulaire (feature-based) organisée en couches strictes :

```text
Router (HTTP & validation Pydantic 2)
  └── Service (Règles métier, notifications & logs)
        └── Repository (Accès données SQLAlchemy 2)
              └── PostgreSQL 16