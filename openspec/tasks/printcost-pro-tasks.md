# Tasks: PrintCost Pro

## Iteración 1: Configuración del proyecto y BD
- [x] 1.1 Init FastAPI project structure and dependencies (`requirements.txt`) [Low]
- [x] 1.2 Setup PostgreSQL and SQLAlchemy models (`src/models/print_job.py`) [Low]
- [ ] 1.3 Setup Docker containers for FastAPI, PostgreSQL, and Redis [Medium]
- [ ] 1.4 Implement database initialization and migration scripts [Low]

## Iteración 2: Motor de análisis (Core CMYK)
- [x] 2.1 Implement `src/services/analysis_engine.py` for PDF analysis (PyMuPDF, NumPy) [High]
- [ ] 2.2 Implement business logic for cost estimation (RN1-RN6) [Medium]
- [ ] 2.3 Implement Celery task `src/tasks/estimation.py` for async processing [Medium]

## Iteración 3: API Endpoints
- [ ] 3.1 Implement `POST /api/v1/quotes/estimate` for job submission [Low]
- [ ] 3.2 Implement status polling and result retrieval API endpoints [Low]
- [ ] 3.3 Implement admin CRUD endpoints for pricing (Toner, Paper, Wear, Finishes) [Medium]

## Iteración 4: Integración Frontend
- [ ] 4.1 Develop estimation forms (upload, parameters, finishes) [Medium]
- [ ] 4.2 Implement result polling mechanism [Low]
- [ ] 4.3 Implement UI for displaying detailed cost breakdown [Medium]

## Iteración 5: Verificación y testeo
- [ ] 5.1 Unit tests for `src/services/engine.py` [Medium]
- [ ] 5.2 Integration tests for Celery task flow and database updates [Medium]
- [ ] 5.3 E2E test for the full estimation flow [High]
