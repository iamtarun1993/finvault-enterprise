# Changelog

Backend changes are listed in chronological order.

## 2027-01-01

### Document backend setup and authentication

- Added backend setup documentation for PostgreSQL configuration, service
  startup, and the health endpoint.
- Documented user registration with email, password, and full name; passwords
  are hashed before storage, and duplicate registrations return HTTP `400`.
- Documented login behavior, including HTTP `401` for invalid credentials and
  a signed JWT access token with a 30-minute lifetime on success.
