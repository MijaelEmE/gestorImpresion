# Tasks: Admin Dashboard Implementation

## Phase 1: Foundation & Security Middleware (Complexity: Medium)

- [ ] 1.1 Create `src/middleware/auth.py` implementing `BaseHTTPMiddleware` to validate `X-API-Key` header for admin routes.
- [ ] 1.2 Modify `src/main.py` to register the new authentication middleware and scope it to `/api/v1/admin/*` routes.

## Phase 2: Core Admin API (Complexity: Medium)

- [x] 2.1 Implement `GET /api/v1/admin/config/all` in `src/api/v1/admin.py` to return the configuration list in the specified JSON format.

## Phase 3: Web Interface (Complexity: High)

- [ ] 3.1 Develop `src/web/admin.html` including:
    - Editable table structure.
    - JavaScript logic for fetching configurations from `GET /api/v1/admin/config/all`.
    - Loading indicators.
    - Basic functionality for handling table updates (to be finalized).

## Phase 4: Testing & Verification (Complexity: Medium)

- [ ] 4.1 Write unit tests for `src/middleware/auth.py` covering scenarios: valid API key, invalid API key, and missing API key header.
- [ ] 4.2 Write integration tests for `GET /api/v1/admin/config/all` ensuring 200 OK with valid key and 401 Unauthorized otherwise.
- [ ] 4.3 Conduct E2E verification of the UI interactions with the API, ensuring configurations load correctly and updates trigger appropriate feedback.
