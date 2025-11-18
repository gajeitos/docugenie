# Timekeeping System Backend Documentation

## 1. Project Overview

The Timekeeping System is a robust backend application built using FastAPI, designed to manage employee time entries through a QR-based system with integrated GPS verification. It provides functionalities for user authentication, user management, location management, QR code generation and validation, time entry tracking, and reporting.

*   **Application Name**: Timekeeping System
*   **Version**: 1.0.0
*   **Description**: QR-based timekeeping system with GPS verification
*   **API Documentation**: `/api/docs` (Swagger UI), `/api/redoc` (ReDoc)
*   **OpenAPI Specification**: `/api/openapi.json`

## 2. Features

*   **User Authentication**: Secure login and token refresh using JWT (Access and Refresh tokens).
*   **User Management**: Admin-only endpoints for creating, listing, retrieving, updating, and soft-deleting users. Supports filtering and pagination.
*   **Location Management**: Admin-only endpoints for creating, listing, retrieving, updating, and soft-deleting physical locations with geographical coordinates and radius.
*   **QR Code Management**: Admin-only endpoints to generate and regenerate location-specific QR codes for clock-in/clock-out. QR codes are encrypted and time-limited.
*   **Time Entry Tracking**: Employees can clock in and clock out using QR codes and GPS verification. Tracks clock-in/out times, locations, and calculates total hours.
*   **Geolocation Verification**: Utilizes the Haversine formula to calculate distances and verify if an employee is within the allowed radius of a location during clock-in/out.
*   **Reporting**: Provides a summary report of time entries for users, including total hours, days worked, and hours by location. Admins can view reports for any user, while employees can only view their own.
*   **Audit Logging**: Records significant actions such as user creation, updates, deletions, login attempts, clock-in, clock-out, and QR code regenerations.
*   **Centralized Configuration**: Manages application settings, database credentials, security keys, and other parameters via environment variables.
*   **CORS Configuration**: Configured to allow requests from specified origins.
*   **Robust Exception Handling**: Custom handlers for validation errors, database errors, and general exceptions.

## 3. Setup and Installation

### Prerequisites

*   Python 3.9+
*   A relational database (e.g., MySQL, PostgreSQL) compatible with SQLAlchemy.
*   `pip` (Python package installer)

### Steps

1.  **Clone the repository**:
    ```bash
    git clone <repository_url>
    cd timekeeping-system
    ```

2.  **Create a virtual environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: A `requirements.txt` file is assumed to exist based on the project structure.)*

4.  **Configure Environment Variables**:
    Create a `.env` file in the project root directory based on the `app/config.py` settings.
    Example `.env` file:
    ```
    APP_NAME="Timekeeping System"
    VERSION="1.0.0"
    DEBUG=True

    DATABASE_URL="mysql+pymysql://user:password@localhost:3306/timekeeping"

    SECRET_KEY="your-super-secret-key-for-jwt"
    ALGORITHM="HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES=60
    REFRESH_TOKEN_EXPIRE_DAYS=7

    QR_CODE_EXPIRY_MINUTES=5
    QR_ENCRYPTION_KEY="this-is-a-32-byte-secret-key-for-qr" # Must be 32 bytes for AES-256

    DEFAULT_LOCATION_RADIUS_METERS=50
    GPS_ACCURACY_GRACE_METERS=20

    ALLOWED_ORIGINS=["http://localhost:3000", "http://localhost:8080"]
    RATE_LIMIT_PER_MINUTE=60
    ```
    **Important**: Change `SECRET_KEY` and `QR_ENCRYPTION_KEY` to strong, unique values in production. `QR_ENCRYPTION_KEY` must be exactly 32 bytes long.

5.  **Initialize the Database**:
    The project includes a script to create tables and populate initial data.
    ```bash
    python scripts/init_db.py
    ```
    This will create an admin user (`admin@example.com` / `admin123`) and some sample employee users and locations.

6.  **Run the Application**:
    ```bash
    uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
    ```
    The API will be accessible at `http://localhost:8000`.
    API documentation (Swagger UI) will be available at `http://localhost:8000/api/docs`.

## 4. Configuration

The application's configuration is managed through the `app/config.py` file, which uses `pydantic_settings` to load settings from environment variables or a `.env` file.

| Setting                       | Description                                                              | Default Value                                     |
| :---------------------------- | :----------------------------------------------------------------------- | :------------------------------------------------ |
| `APP_NAME`                    | Name of the application.                                                 | "Timekeeping System"                              |
| `VERSION`                     | Application version.                                                     | "1.0.0"                                           |
| `DEBUG`                       | Enable/disable debug mode.                                               | `False`                                           |
| `DATABASE_URL`                | SQLAlchemy database connection string.                                   | "mysql+pymysql://user:password@localhost:3306/timekeeping" |
| `SECRET_KEY`                  | Secret key for JWT token signing. **CRITICAL for security.**             | "your-secret-key-change-this-in-production"       |
| `ALGORITHM`                   | Hashing algorithm for JWT.                                               | "HS256"                                           |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Expiration time for access tokens in minutes.                            | 60                                                |
| `REFRESH_TOKEN_EXPIRE_DAYS`   | Expiration time for refresh tokens in days.                              | 7                                                 |
| `QR_CODE_EXPIRY_MINUTES`      | Expiration time for generated QR codes in minutes.                       | 5                                                 |
| `QR_ENCRYPTION_KEY`           | 32-byte encryption key for QR code data (AES-256). **CRITICAL.**         | "your-32-byte-encryption-key-here"                |
| `DEFAULT_LOCATION_RADIUS_METERS` | Default radius for location validation if not specified per location. | 50                                                |
| `GPS_ACCURACY_GRACE_METERS`   | Grace period in meters for GPS accuracy during location validation.      | 20                                                |
| `ALLOWED_ORIGINS`             | List of allowed origins for CORS.                                        | `["http://localhost:3000", "http://localhost:8080"]` |
| `RATE_LIMIT_PER_MINUTE`       | (Not explicitly used in provided code, but defined) Rate limit.          | 60                                                |

## 5. Database Schema

The application uses SQLAlchemy ORM with a declarative base to define its database models.

### `User` Model (`app/models/user.py`)

Represents an employee or administrator in the system.

*   **`id`**: Primary Key, Integer, Indexed.
*   **`email`**: String (255), Unique, Not Null, Indexed.
*   **`password_hash`**: String (255), Not Null (bcrypt hash).
*   **`first_name`**: String (100), Not Null.
*   **`last_name`**: String (100), Not Null.
*   **`role`**: Enum (`UserRole`: `ADMIN`, `EMPLOYEE`), Default `EMPLOYEE`, Indexed.
*   **`is_active`**: Boolean, Default `True`.
*   **`created_at`**: DateTime (timezone=True), Server Default `func.now()`.
*   **`updated_at`**: DateTime (timezone=True), Server Default `func.now()`, On Update `func.now()`.
*   **Relationships**:
    *   `time_entries`: One-to-Many with `TimeEntry` (cascades delete).
    *   `audit_logs`: One-to-Many with `AuditLog`.

### `Location` Model (`app/models/location.py`)

Represents a physical location where employees can clock in/out.

*   **`id`**: Primary Key, Integer, Indexed.
*   **`name`**: String (255), Not Null.
*   **`address`**: Text.
*   **`latitude`**: Numeric (10, 8), Not Null.
*   **`longitude`**: Numeric (11, 8), Not Null.
*   **`radius_meters`**: Integer, Default 50.
*   **`is_active`**: Boolean, Default `True`, Indexed.
*   **`created_at`**: DateTime (timezone=True), Server Default `func.now()`.
*   **`updated_at`**: DateTime (timezone=True), Server Default `func.now()`, On Update `func.now()`.
*   **Relationships**:
    *   `qr_codes`: One-to-Many with `QRCode` (cascades delete).
    *   `time_entries`: One-to-Many with `TimeEntry`.

### `QRCode` Model (`app/models/qr_code.py`)

Stores metadata about generated QR codes for locations.

*   **`id`**: Primary Key, Integer, Indexed.
*   **`location_id`**: Foreign Key to `locations.id` (ondelete="CASCADE"), Not Null.
*   **`code_hash`**: String (255), Unique, Not Null, Indexed (SHA-256 hash of encrypted QR data).
*   **`expires_at`**: DateTime (timezone=True), Not Null, Indexed.
*   **`is_active`**: Boolean, Default `True`.
*   **`created_at`**: DateTime (timezone=True), Server Default `func.now()`.
*   **Relationships**:
    *   `location`: Many-to-One with `Location`.

### `TimeEntry` Model (`app/models/time_entry.py`)

Records an employee's clock-in and clock-out events.

*   **`id`**: Primary Key, Integer, Indexed.
*   **`user_id`**: Foreign Key to `users.id` (ondelete="CASCADE"), Not Null.
*   **`location_id`**: Foreign Key to `locations.id` (ondelete="CASCADE"), Not Null.
*   **`clock_in_time`**: DateTime (timezone=True), Not Null, Indexed.
*   **`clock_in_latitude`**: Numeric (10, 8), Not Null.
*   **`clock_in_longitude`**: Numeric (11, 8), Not Null.
*   **`clock_out_time`**: DateTime (timezone=True), Nullable, Indexed.
*   **`clock_out_latitude`**: Numeric (10, 8), Nullable.
*   **`clock_out_longitude`**: Numeric (11, 8), Nullable.
*   **`total_hours`**: Numeric (5, 2), Nullable.
*   **`notes`**: Text, Nullable.
*   **`created_at`**: DateTime (timezone=True), Server Default `func.now()`.
*   **`updated_at`**: DateTime (timezone=True), Server Default `func.now()`, On Update `func.now()`.
*   **Relationships**:
    *   `user`: Many-to-One with `User`.
    *   `location`: Many-to-One with `Location`.

### `AuditLog` Model (`app/models/audit_log.py`)

Records audit trails for significant actions.

*   **`id`**: Primary Key, Integer, Indexed.
*   **`user_id`**: Foreign Key to `users.id` (ondelete="SET NULL"), Nullable.
*   **`action`**: String (100), Not Null, Indexed (e.g., "LOGIN_SUCCESS", "USER_CREATED").
*   **`entity_type`**: String (50), Not Null (e.g., "user", "location", "time_entry").
*   **`entity_id`**: Integer, Nullable (ID of the affected entity).
*   **`details`**: JSON, Nullable (additional context for the action).
*   **`ip_address`**: String (45), Nullable.
*   **`user_agent`**: Text, Nullable.
*   **`created_at`**: DateTime (timezone=True), Server Default `func.now()`, Indexed.
*   **Relationships**:
    *   `user`: Many-to-One with `User`.

## 6. API Endpoints (v1)

All API endpoints are prefixed with `/api/v1`.

### 6.1. Authentication (`/api/v1/auth`)

*   **`POST /api/v1/auth/login`**
    *   **Description**: Authenticates a user with email and password, returning access and refresh JWT tokens.
    *   **Request Body**: `LoginRequest` (email, password)
    *   **Response**: `TokenResponse` (access_token, refresh_token, token_type, expires_in)
    *   **Audit Log**: `LOGIN_SUCCESS` on success, `LOGIN_FAILED` on failure.

*   **`POST /api/v1/auth/refresh`**
    *   **Description**: Refreshes an expired access token using a valid refresh token.
    *   **Request Body**: `RefreshTokenRequest` (refresh_token)
    *   **Response**: `dict` (access_token, token_type, expires_in)

*   **`POST /api/v1/auth/logout`**
    *   **Description**: Placeholder for user logout. Clients should discard tokens.
    *   **Response**: `204 No Content`

### 6.2. User Management (`/api/v1/users`)

**Requires Admin Role**

*   **`GET /api/v1/users`**
    *   **Description**: Retrieves a paginated list of users. Supports filtering by role, active status, and search by email, first name, or last name.
    *   **Query Parameters**: `page` (int, default 1), `limit` (int, default 20), `role` (UserRole, optional), `is_active` (bool, optional), `search` (str, optional).
    *   **Response**: `UsersListResponse` (list of `UserResponse`, total, page, limit)

*   **`POST /api/v1/users`**
    *   **Description**: Creates a new user.
    *   **Request Body**: `UserCreate` (email, password, first_name, last_name, role)
    *   **Response**: `UserResponse`
    *   **Audit Log**: `USER_CREATED`

*   **`GET /api/v1/users/{user_id}`**
    *   **Description**: Retrieves a user by their ID.
    *   **Path Parameter**: `user_id` (int)
    *   **Response**: `UserResponse`

*   **`PUT /api/v1/users/{user_id}`**
    *   **Description**: Updates an existing user's details.
    *   **Path Parameter**: `user_id` (int)
    *   **Request Body**: `UserUpdate` (optional fields: first_name, last_name, role, is_active)
    *   **Response**: `UserResponse`
    *   **Audit Log**: `USER_UPDATED`

*   **`DELETE /api/v1/users/{user_id}`**
    *   **Description**: Soft deletes a user by setting `is_active` to `False`. Prevents self-deletion.
    *   **Path Parameter**: `user_id` (int)
    *   **Response**: `204 No Content`
    *   **Audit Log**: `USER_DELETED`

### 6.3. Location Management (`/api/v1/locations`)

**Requires Admin Role**

*   **`GET /api/v1/locations`**
    *   **Description**: Retrieves a list of all locations. Supports filtering by active status.
    *   **Query Parameters**: `is_active` (bool, optional).
    *   **Response**: `LocationsListResponse` (list of `LocationResponse`)

*   **`POST /api/v1/locations`**
    *   **Description**: Creates a new location. Validates coordinates.
    *   **Request Body**: `LocationCreate` (name, address, latitude, longitude, radius_meters)
    *   **Response**: `LocationResponse`
    *   **Audit Log**: `LOCATION_CREATED`

*   **`GET /api/v1/locations/{location_id}`**
    *   **Description**: Retrieves a location by its ID.
    *   **Path Parameter**: `location_id` (int)
    *   **Response**: `LocationResponse`

*   **`PUT /api/v1/locations/{location_id}`**
    *   **Description**: Updates an existing location's details. Validates coordinates if updated.
    *   **Path Parameter**: `location_id` (int)
    *   **Request Body**: `LocationUpdate` (optional fields: name, address, latitude, longitude, radius_meters, is_active)
    *   **Response**: `LocationResponse`
    *   **Audit Log**: `LOCATION_UPDATED`

*   **`DELETE /api/v1/locations/{location_id}`**
    *   **Description**: Soft deletes a location by setting `is_active` to `False`.
    *   **Path Parameter**: `location_id` (int)
    *   **Response**: `204 No Content`
    *   **Audit Log**: `LOCATION_DELETED`

### 6.4. QR Code Management (`/api/v1/locations/{location_id}/qr-code`)

**Requires Admin Role**

*   **`GET /api/v1/locations/{location_id}/qr-code`**
    *   **Description**: Retrieves the current active QR code for a specific location. If no active or an expired QR code exists, a new one is generated.
    *   **Path Parameter**: `location_id` (int)
    *   **Response**: `dict` (qr_code_data, expires_at, qr_image_base64)

*   **`POST /api/v1/locations/{location_id}/qr-code/regenerate`**
    *   **Description**: Manually regenerates a new QR code for a specific location, deactivating any existing ones.
    *   **Path Parameter**: `location_id` (int)
    *   **Response**: `dict` (qr_code_data, expires_at, qr_image_base64)
    *   **Audit Log**: `QR_CODE_REGENERATED`

### 6.5. Time Entries (`/api/v1/time-entries`)

*   **`POST /api/v1/time-entries/clock-in`**
    *   **Description**: Records a clock-in event for the authenticated user at a location using a QR code and GPS coordinates.
    *   **Request Body**: `ClockInRequest` (qr_code_data, latitude, longitude, timestamp)
    *   **Response**: `ClockInResponse`
    *   **Audit Log**: `CLOCK_IN`

*   **`POST /api/v1/time-entries/clock-out`**
    *   **Description**: Records a clock-out event for the authenticated user from their active time entry, using a QR code and GPS coordinates. Calculates total hours.
    *   **Request Body**: `ClockOutRequest` (qr_code_data, latitude, longitude, timestamp, notes)
    *   **Response**: `ClockOutResponse`
    *   **Audit Log**: `CLOCK_OUT`

*   **`GET /api/v1/time-entries/current`**
    *   **Description**: Retrieves the current active (not yet clocked out) time entry for the logged-in user.
    *   **Response**: `CurrentTimeEntryResponse`

*   **`GET /api/v1/time-entries`**
    *   **Description**: Retrieves a paginated list of time entries. Regular users see their own; Admins can filter by `user_id`. Supports filtering by location, start/end dates.
    *   **Query Parameters**: `user_id` (int, optional, Admin only), `location_id` (int, optional), `start_date` (date, optional), `end_date` (date, optional), `page` (int, default 1), `limit` (int, default 20).
    *   **Response**: `TimeEntriesListResponse` (list of `TimeEntryDetailResponse`, total, page, limit)

*   **`GET /api/v1/time-entries/{entry_id}`**
    *   **Description**: Retrieves a specific time entry by its ID. Regular users can only access their own entries.
    *   **Path Parameter**: `entry_id` (int)
    *   **Response**: `TimeEntryDetailResponse`

### 6.6. Reports (`/api/v1/reports`)

*   **`GET /api/v1/reports/summary`**
    *   **Description**: Generates a time entry summary report for a user. Includes total hours, days worked, average hours per day, and hours by location. Regular users see their own summary; Admins can specify `user_id`.
    *   **Query Parameters**: `user_id` (int, optional, Admin only), `start_date` (date, optional), `end_date` (date, optional).
    *   **Response**: `ReportSummaryResponse`

## 7. Services

### 7.1. `GeolocationService` (`app/services/geolocation_service.py`)

Provides utilities for geographical calculations and validations.

*   **`haversine_distance(lat1, lon1, lat2, lon2) -> float`**:
    *   Calculates the great-circle distance between two points on Earth using the Haversine formula.
    *   Returns distance in meters.
*   **`validate_location(user_lat, user_lon, location_lat, location_lon, allowed_radius) -> Tuple[bool, float]`**:
    *   Validates if a user's coordinates are within an allowed radius of a given location.
    *   Includes a `GPS_ACCURACY_GRACE_METERS` from settings.
    *   Returns a tuple: `(is_valid, actual_distance_in_meters)`.
*   **`validate_coordinates(lat, lon) -> bool`**:
    *   Checks if latitude and longitude values are within valid geographical ranges (-90 to 90 for latitude, -180 to 180 for longitude).

### 7.2. `QRService` (`app/services/qr_service.py`)

Handles the generation, encryption, decryption, and validation of QR codes.

*   **`_get_encryption_key() -> bytes`**:
    *   Internal method to retrieve and hash the `QR_ENCRYPTION_KEY` from settings, ensuring it's 32 bytes for AES-256.
*   **`_encrypt_payload(payload: Dict) -> str`**:
    *   Encrypts a JSON payload using AES-256-CBC.
    *   Returns a base64 encoded string with the IV prepended.
*   **`_decrypt_payload(encrypted_data: str) -> Dict`**:
    *   Decrypts a base64 encoded string to retrieve the original JSON payload.
    *   Raises `ValueError` on decryption failure.
*   **`generate_qr_code_data(location_id: int) -> Dict`**:
    *   Generates the payload for a QR code, including `location_id`, `issued_at`, `expires_at`, and a `nonce`.
    *   Encrypts the payload and calculates its SHA-256 hash.
    *   Returns a dictionary containing `encrypted_data`, `code_hash`, `expires_at`, and `location_id`.
*   **`validate_qr_code_data(encrypted_data: str) -> Dict`**:
    *   Decrypts and validates the QR code data.
    *   Checks for required fields and expiration.
    *   Raises `ValueError` if the QR code is invalid or expired.
*   **`generate_qr_image(data: str) -> str`**:
    *   Generates a QR code image (PNG format) from the provided data.
    *   Returns the image as a base64 encoded string (data URI).
*   **`calculate_code_hash(encrypted_data: str) -> str`**:
    *   Calculates the SHA-256 hash of the encrypted QR code data.

## 8. Utilities

### 8.1. `security.py` (`app/utils/security.py`)

Provides functions for password hashing and JWT token management.

*   **`verify_password(plain_password: str, hashed_password: str) -> bool`**:
    *   Verifies a plain-text password against a bcrypt hashed password.
*   **`get_password_hash(password: str) -> str`**:
    *   Hashes a plain-text password using bcrypt.
*   **`create_access_token(data: Dict, expires_delta: Optional[timedelta] = None) -> str`**:
    *   Creates a JWT access token with a configurable expiration time.
*   **`create_refresh_token(data: Dict) -> str`**:
    *   Creates a JWT refresh token with a longer expiration time.
*   **`decode_token(token: str) -> Dict`**:
    *   Decodes and validates a JWT token. Raises `HTTPException` on invalid token.
*   **`validate_token_type(payload: Dict, expected_type: str)`**:
    *   Ensures the decoded JWT payload has the expected token type ("access" or "refresh"). Raises `HTTPException` if types don't match.

## 9. Exception Handling

The FastAPI application includes global exception handlers for common error types:

*   **`RequestValidationError` (HTTP 422 Unprocessable Entity)**: Handles validation errors from Pydantic models, returning detailed error messages.
*   **`SQLAlchemyError` (HTTP 500 Internal Server Error)**: Catches database-related errors, providing a generic "Database error occurred" message in production and the full exception string in debug mode.
*   **`Exception` (HTTP 500 Internal Server Error)**: A general catch-all for any unhandled exceptions, providing a generic "An unexpected error occurred" message in production and the full exception string in debug mode.

## 10. Dependencies and Authentication

The `app/api/deps.py` module defines FastAPI dependencies for authentication and audit logging.

*   **`get_current_user`**:
    *   Extracts and decodes the JWT access token from the `Authorization` header.
    *   Retrieves the corresponding `User` object from the database.
    *   Ensures the user is active.
    *   Raises `HTTPException` for invalid credentials or inactive users.
*   **`get_current_active_user`**:
    *   An alias for `get_current_user`, used for endpoints requiring any active authenticated user.
*   **`get_current_admin_user`**:
    *   Depends on `get_current_user` and additionally verifies that the user's `role` is `ADMIN`.
    *   Raises `HTTPException` (403 Forbidden) if the user is not an admin.
*   **`create_audit_log`**:
    *   A utility function to create `AuditLog` entries in the database.
    *   Automatically captures `ip_address` and `user_agent` from the request if available.

## 11. Testing

The project includes a basic test suite using `pytest`.

*   **`tests/test_example.py`**: Contains unit tests for the `GeolocationService`, covering distance calculations and location validations.

To run tests:
```bash
pytest
```

## 12. Database Initialization Script

*   **`scripts/init_db.py`**:
    *   A standalone Python script to initialize the database.
    *   Creates all tables defined by SQLAlchemy models.
    *   Populates the database with:
        *   An admin user (`admin@example.com` / `admin123`).
        *   Several employee users.
        *   Sample locations (Main Office, Branch Office, Warehouse).
    *   Designed to be run once during initial setup.
