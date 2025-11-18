# Timekeeping System API Documentation

## Introduction
This document provides a comprehensive overview of the Timekeeping System API, a QR-based timekeeping system with GPS verification.

**Version**: 1.0.0
**Base URL**: `/api/v1`

## Authentication

The API uses `BearerAuth` for authentication. This involves sending a JWT (JSON Web Token) in the `Authorization` header of your requests.

**Scheme**: Bearer
**Format**: JWT

Example:
```
Authorization: Bearer <your_access_token>
```

## API Endpoints

### Authentication
Operations related to user authentication and token management.

#### Login
`POST /auth/login`
**Summary**: Authenticate user and return JWT tokens
**Operation ID**: `login`

**Request Body**:
`application/json`
```json
{
  "email": "user@example.com",
  "password": "string"
}
```
**Responses**:
*   **200 OK**: Successful login, returns access and refresh tokens
    ```json
    {
      "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      "token_type": "bearer",
      "expires_in": 3600
    }
    ```
*   **401 Unauthorized**: Incorrect email or password / User not found or inactive
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **403 Forbidden**: User account is inactive
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```

#### Refresh Token
`POST /auth/refresh`
**Summary**: Refresh access token using refresh token
**Operation ID**: `refresh_token`

**Request Body**:
`application/json`
```json
{
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```
**Responses**:
*   **200 OK**: New access token generated
    ```json
    {
      "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      "token_type": "bearer",
      "expires_in": 3600
    }
    ```
*   **401 Unauthorized**: Invalid refresh token / User not found or inactive
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```

#### Logout
`POST /auth/logout`
**Summary**: Logout user (client should discard tokens)
**Operation ID**: `logout`
**Security**: BearerAuth

**Responses**:
*   **204 No Content**: Successfully logged out
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```

### User Management
Operations related to user accounts (Admin only).

#### Get List of Users
`GET /users`
**Summary**: Get list of users (Admin only)
**Description**: Supports pagination, filtering by role and active status, and search
**Operation ID**: `list_users`
**Security**: BearerAuth

**Parameters**:
*   `page` (query, integer, optional): Page number for pagination. Minimum: 1, Default: 1.
*   `limit` (query, integer, optional): Number of items per page. Minimum: 1, Maximum: 100, Default: 20.
*   `role` (query, string, optional): Filter by user role. Enum: `admin`, `employee`.
*   `is_active` (query, boolean, optional): Filter by active status.
*   `search` (query, string, optional): Search by email, first name, or last name.

**Responses**:
*   **200 OK**: List of users
    ```json
    {
      "users": [
        {
          "email": "john.doe@example.com",
          "first_name": "John",
          "last_name": "Doe",
          "role": "employee",
          "id": 1,
          "is_active": true,
          "created_at": "2023-10-27T09:00:00Z",
          "updated_at": "2023-10-27T09:00:00Z"
        }
      ],
      "total": 10,
      "page": 1,
      "limit": 20
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **403 Forbidden**: Admin privileges required
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```

#### Create a New User
`POST /users`
**Summary**: Create a new user (Admin only)
**Operation ID**: `create_user`
**Security**: BearerAuth

**Request Body**:
`application/json`
```json
{
  "email": "john.doe@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "role": "employee",
  "password": "password123"
}
```
**Responses**:
*   **201 Created**: User created successfully
    ```json
    {
      "email": "john.doe@example.com",
      "first_name": "John",
      "last_name": "Doe",
      "role": "employee",
      "id": 1,
      "is_active": true,
      "created_at": "2023-10-27T09:00:00Z",
      "updated_at": "2023-10-27T09:00:00Z"
    }
    ```
*   **400 Bad Request**: Email already registered
    ```json
    {
      "detail": "Email already registered",
      "message": "Bad Request"
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **403 Forbidden**: Admin privileges required
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **422 Unprocessable Entity**: Validation error
    ```json
    {
      "detail": [
        {
          "loc": [
            "body",
            "email"
          ],
          "msg": "value is not a valid email address",
          "type": "value_error.email"
        }
      ],
      "message": "Validation error"
    }
    ```

#### Get User by ID
`GET /users/{user_id}`
**Summary**: Get user by ID (Admin only)
**Operation ID**: `get_user`
**Security**: BearerAuth

**Parameters**:
*   `user_id` (path, integer, required): ID of the user to retrieve. Minimum: 1.

**Responses**:
*   **200 OK**: User details
    ```json
    {
      "email": "john.doe@example.com",
      "first_name": "John",
      "last_name": "Doe",
      "role": "employee",
      "id": 1,
      "is_active": true,
      "created_at": "2023-10-27T09:00:00Z",
      "updated_at": "2023-10-27T09:00:00Z"
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **403 Forbidden**: Admin privileges required
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **404 Not Found**: User not found
    ```json
    {
      "detail": "User not found",
      "message": "Not Found"
    }
    ```

#### Update User
`PUT /users/{user_id}`
**Summary**: Update user (Admin only)
**Operation ID**: `update_user`
**Security**: BearerAuth

**Parameters**:
*   `user_id` (path, integer, required): ID of the user to update. Minimum: 1.

**Request Body**:
`application/json`
```json
{
  "first_name": "Jonathan",
  "last_name": "Smith",
  "role": "admin",
  "is_active": true
}
```
**Responses**:
*   **200 OK**: User updated successfully
    ```json
    {
      "email": "john.doe@example.com",
      "first_name": "Jonathan",
      "last_name": "Smith",
      "role": "admin",
      "id": 1,
      "is_active": true,
      "created_at": "2023-10-27T09:00:00Z",
      "updated_at": "2023-10-27T10:00:00Z"
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **403 Forbidden**: Admin privileges required
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **404 Not Found**: User not found
    ```json
    {
      "detail": "User not found",
      "message": "Not Found"
    }
    ```
*   **422 Unprocessable Entity**: Validation error
    ```json
    {
      "detail": [
        {
          "loc": [
            "body",
            "role"
          ],
          "msg": "value is not a valid enumeration member",
          "type": "type_error.enum"
        }
      ],
      "message": "Validation error"
    }
    ```

#### Soft Delete User
`DELETE /users/{user_id}`
**Summary**: Soft delete user by setting is_active to False (Admin only)
**Operation ID**: `delete_user`
**Security**: BearerAuth

**Parameters**:
*   `user_id` (path, integer, required): ID of the user to delete. Minimum: 1.

**Responses**:
*   **204 No Content**: User soft deleted successfully
*   **400 Bad Request**: Cannot delete your own account
    ```json
    {
      "detail": "Cannot delete your own account",
      "message": "Bad Request"
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **403 Forbidden**: Admin privileges required
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **404 Not Found**: User not found
    ```json
    {
      "detail": "User not found",
      "message": "Not Found"
    }
    ```

### Location Management
Operations related to managing locations (Admin only).

#### Get List of Locations
`GET /locations`
**Summary**: Get list of all locations (Admin only)
**Operation ID**: `list_locations`
**Security**: BearerAuth

**Parameters**:
*   `is_active` (query, boolean, optional): Filter by active status.

**Responses**:
*   **200 OK**: List of locations
    ```json
    {
      "locations": [
        {
          "name": "Main Office",
          "address": "123 Main St",
          "latitude": 40.7128,
          "longitude": -74.006,
          "radius_meters": 50,
          "id": 1,
          "is_active": true,
          "created_at": "2023-10-27T09:00:00Z",
          "updated_at": "2023-10-27T09:00:00Z"
        }
      ]
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **403 Forbidden**: Admin privileges required
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```

#### Create a New Location
`POST /locations`
**Summary**: Create a new location (Admin only)
**Operation ID**: `create_location`
**Security**: BearerAuth

**Request Body**:
`application/json`
```json
{
  "name": "Main Office",
  "address": "123 Main St",
  "latitude": 40.7128,
  "longitude": -74.006,
  "radius_meters": 50
}
```
**Responses**:
*   **201 Created**: Location created successfully
    ```json
    {
      "name": "Main Office",
      "address": "123 Main St",
      "latitude": 40.7128,
      "longitude": -74.006,
      "radius_meters": 50,
      "id": 1,
      "is_active": true,
      "created_at": "2023-10-27T09:00:00Z",
      "updated_at": "2023-10-27T09:00:00Z"
    }
    ```
*   **400 Bad Request**: Invalid coordinates
    ```json
    {
      "detail": "Invalid coordinates",
      "message": "Bad Request"
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **403 Forbidden**: Admin privileges required
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **422 Unprocessable Entity**: Validation error
    ```json
    {
      "detail": [
        {
          "loc": [
            "body",
            "latitude"
          ],
          "msg": "Latitude must be between -90 and 90",
          "type": "value_error"
        }
      ],
      "message": "Validation error"
    }
    ```

#### Get Location by ID
`GET /locations/{location_id}`
**Summary**: Get location by ID (Admin only)
**Operation ID**: `get_location`
**Security**: BearerAuth

**Parameters**:
*   `location_id` (path, integer, required): ID of the location to retrieve. Minimum: 1.

**Responses**:
*   **200 OK**: Location details
    ```json
    {
      "name": "Main Office",
      "address": "123 Main St",
      "latitude": 40.7128,
      "longitude": -74.006,
      "radius_meters": 50,
      "id": 1,
      "is_active": true,
      "created_at": "2023-10-27T09:00:00Z",
      "updated_at": "2023-10-27T09:00:00Z"
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **403 Forbidden**: Admin privileges required
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **404 Not Found**: Location not found
    ```json
    {
      "detail": "Location not found",
      "message": "Not Found"
    }
    ```

#### Update Location
`PUT /locations/{location_id}`
**Summary**: Update location (Admin only)
**Operation ID**: `update_location`
**Security**: BearerAuth

**Parameters**:
*   `location_id` (path, integer, required): ID of the location to update. Minimum: 1.

**Request Body**:
`application/json`
```json
{
  "name": "New Main Office Name",
  "address": "456 New Address",
  "latitude": 40.713,
  "longitude": -74.0062,
  "radius_meters": 60,
  "is_active": true
}
```
**Responses**:
*   **200 OK**: Location updated successfully
    ```json
    {
      "name": "New Main Office Name",
      "address": "456 New Address",
      "latitude": 40.713,
      "longitude": -74.0062,
      "radius_meters": 60,
      "id": 1,
      "is_active": true,
      "created_at": "2023-10-27T09:00:00Z",
      "updated_at": "2023-10-27T10:00:00Z"
    }
    ```
*   **400 Bad Request**: Invalid coordinates
    ```json
    {
      "detail": "Invalid coordinates",
      "message": "Bad Request"
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **403 Forbidden**: Admin privileges required
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **404 Not Found**: Location not found
    ```json
    {
      "detail": "Location not found",
      "message": "Not Found"
    }
    ```
*   **422 Unprocessable Entity**: Validation error
    ```json
    {
      "detail": [
        {
          "loc": [
            "body",
            "latitude"
          ],
          "msg": "Latitude must be between -90 and 90",
          "type": "value_error"
        }
      ],
      "message": "Validation error"
    }
    ```

#### Soft Delete Location
`DELETE /locations/{location_id}`
**Summary**: Soft delete location by setting is_active to False (Admin only)
**Operation ID**: `delete_location`
**Security**: BearerAuth

**Parameters**:
*   `location_id` (path, integer, required): ID of the location to delete. Minimum: 1.

**Responses**:
*   **204 No Content**: Location soft deleted successfully
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **403 Forbidden**: Admin privileges required
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **404 Not Found**: Location not found
    ```json
    {
      "detail": "Location not found",
      "message": "Not Found"
    }
    ```

### QR Code Management
Operations related to generating and managing QR codes for locations (Admin only).

#### Get Current Active QR Code for a Location
`GET /locations/{location_id}/qr-code`
**Summary**: Get current active QR code for a location (Admin only)
**Description**: Generates new one if none exists or if expired
**Operation ID**: `get_qr_code`
**Security**: BearerAuth

**Parameters**:
*   `location_id` (path, integer, required): ID of the location. Minimum: 1.

**Responses**:
*   **200 OK**: QR code data and image
    ```json
    {
      "qr_code_data": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      "expires_at": "2023-10-27T10:05:00Z",
      "qr_image_base64": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAA..."
    }
    ```
*   **400 Bad Request**: Location is inactive
    ```json
    {
      "detail": "Location is inactive",
      "message": "Bad Request"
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **403 Forbidden**: Admin privileges required
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **404 Not Found**: Location not found
    ```json
    {
      "detail": "Location not found",
      "message": "Not Found"
    }
    ```

#### Regenerate QR Code for a Location
`POST /locations/{location_id}/qr-code/regenerate`
**Summary**: Manually regenerate QR code for a location (Admin only)
**Operation ID**: `regenerate_qr_code`
**Security**: BearerAuth

**Parameters**:
*   `location_id` (path, integer, required): ID of the location. Minimum: 1.

**Responses**:
*   **200 OK**: New QR code data and image
    ```json
    {
      "qr_code_data": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      "expires_at": "2023-10-27T10:05:00Z",
      "qr_image_base64": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAA..."
    }
    ```
*   **400 Bad Request**: Location is inactive
    ```json
    {
      "detail": "Location is inactive",
      "message": "Bad Request"
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **403 Forbidden**: Admin privileges required
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **404 Not Found**: Location not found
    ```json
    {
      "detail": "Location not found",
      "message": "Not Found"
    }
    ```

### Time Entries
Operations related to clocking in/out and managing time entries.

#### Clock In
`POST /time-entries/clock-in`
**Summary**: Clock in at a location using QR code
**Operation ID**: `clock_in`
**Security**: BearerAuth

**Request Body**:
`application/json`
```json
{
  "qr_code_data": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "latitude": 40.7128,
  "longitude": -74.006,
  "timestamp": "2023-10-27T09:00:00Z"
}
```
**Responses**:
*   **201 Created**: Successfully clocked in
    ```json
    {
      "id": 1,
      "user_id": 1,
      "location": {
        "id": 1,
        "name": "Main Office"
      },
      "clock_in_time": "2023-10-27T09:00:00Z",
      "status": "clocked_in"
    }
    ```
*   **400 Bad Request**: Already clocked in / Invalid QR code / Not at location / Invalid GPS coordinates
    ```json
    {
      "detail": "You are already clocked in. Please clock out first.",
      "message": "Bad Request"
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **404 Not Found**: Location not found or inactive
    ```json
    {
      "detail": "Location not found or inactive",
      "message": "Not Found"
    }
    ```
*   **422 Unprocessable Entity**: Validation error
    ```json
    {
      "detail": [
        {
          "loc": [
            "body",
            "latitude"
          ],
          "msg": "Latitude must be between -90 and 90",
          "type": "value_error"
        }
      ],
      "message": "Validation error"
    }
    ```

#### Clock Out
`POST /time-entries/clock-out`
**Summary**: Clock out from current active time entry using QR code
**Operation ID**: `clock_out`
**Security**: BearerAuth

**Request Body**:
`application/json`
```json
{
  "qr_code_data": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "latitude": 40.7128,
  "longitude": -74.006,
  "timestamp": "2023-10-27T17:00:00Z",
  "notes": "Finished daily tasks."
}
```
**Responses**:
*   **200 OK**: Successfully clocked out
    ```json
    {
      "id": 1,
      "clock_in_time": "2023-10-27T09:00:00Z",
      "clock_out_time": "2023-10-27T17:00:00Z",
      "total_hours": 8.00,
      "status": "clocked_out"
    }
    ```
*   **400 Bad Request**: No active clock-in / Invalid QR code / Not at location / Must clock out at same location / Invalid GPS coordinates
    ```json
    {
      "detail": "No active clock-in found",
      "message": "Bad Request"
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **422 Unprocessable Entity**: Validation error
    ```json
    {
      "detail": [
        {
          "loc": [
            "body",
            "latitude"
          ],
          "msg": "Latitude must be between -90 and 90",
          "type": "value_error"
        }
      ],
      "message": "Validation error"
    }
    ```

#### Get Current Active Time Entry
`GET /time-entries/current`
**Summary**: Get current active time entry for the logged-in user
**Operation ID**: `get_current_time_entry`
**Security**: BearerAuth

**Responses**:
*   **200 OK**: Current active time entry
    ```json
    {
      "id": 1,
      "location": {
        "id": 1,
        "name": "Main Office"
      },
      "clock_in_time": "2023-10-27T09:00:00Z",
      "status": "clocked_in"
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **404 Not Found**: No active clock-in found
    ```json
    {
      "detail": "No active clock-in found",
      "message": "Not Found"
    }
    ```

#### Get List of Time Entries
`GET /time-entries`
**Summary**: Get list of time entries
**Description**: Regular users can only see their own entries. Admins can see all entries and filter by user_id.
**Operation ID**: `list_time_entries`
**Security**: BearerAuth

**Parameters**:
*   `user_id` (query, integer, optional): Filter by user ID (Admin only). Minimum: 1.
*   `location_id` (query, integer, optional): Filter by location ID. Minimum: 1.
*   `start_date` (query, string (date), optional): Filter entries clocked in on or after this date (YYYY-MM-DD).
*   `end_date` (query, string (date), optional): Filter entries clocked in on or before this date (YYYY-MM-DD).
*   `page` (query, integer, optional): Page number for pagination. Minimum: 1, Default: 1.
*   `limit` (query, integer, optional): Number of items per page. Minimum: 1, Maximum: 100, Default: 20.

**Responses**:
*   **200 OK**: List of time entries
    ```json
    {
      "entries": [
        {
          "id": 1,
          "user_id": 1,
          "location_id": 1,
          "clock_in_time": "2023-10-27T09:00:00Z",
          "clock_out_time": "2023-10-27T17:00:00Z",
          "total_hours": 8.00,
          "notes": "Daily work",
          "created_at": "2023-10-27T09:00:00Z",
          "user": {
            "id": 1,
            "first_name": "John",
            "last_name": "Doe"
          },
          "location": {
            "id": 1,
            "name": "Main Office"
          },
          "clock_in_latitude": 40.7128,
          "clock_in_longitude": -74.006,
          "clock_out_latitude": 40.7129,
          "clock_out_longitude": -74.0061
        }
      ],
      "total": 100,
      "page": 1,
      "limit": 20
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```

#### Get Time Entry by ID
`GET /time-entries/{entry_id}`
**Summary**: Get time entry by ID
**Description**: Regular users can only see their own entries.
**Operation ID**: `get_time_entry`
**Security**: BearerAuth

**Parameters**:
*   `entry_id` (path, integer, required): ID of the time entry to retrieve. Minimum: 1.

**Responses**:
*   **200 OK**: Time entry details
    ```json
    {
      "id": 1,
      "user_id": 1,
      "location_id": 1,
      "clock_in_time": "2023-10-27T09:00:00Z",
      "clock_out_time": "2023-10-27T17:00:00Z",
      "total_hours": 8.00,
      "notes": "Daily work",
      "created_at": "2023-10-27T09:00:00Z",
      "user": {
        "id": 1,
        "first_name": "John",
        "last_name": "Doe"
      },
      "location": {
        "id": 1,
        "name": "Main Office"
      },
      "clock_in_latitude": 40.7128,
      "clock_in_longitude": -74.006,
      "clock_out_latitude": 40.7129,
      "clock_out_longitude": -74.0061
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **404 Not Found**: Time entry not found
    ```json
    {
      "detail": "Time entry not found",
      "message": "Not Found"
    }
    ```

### Reports
Operations related to generating timekeeping reports.

#### Get Time Entry Summary Report
`GET /reports/summary`
**Summary**: Get time entry summary report
**Description**: Regular users can only see their own summary. Admins can see any user's summary.
**Operation ID**: `get_time_summary`
**Security**: BearerAuth

**Parameters**:
*   `user_id` (query, integer, optional): ID of the user for whom to generate the report (Admin only). Minimum: 1.
*   `start_date` (query, string (date), optional): Start date for the report period (YYYY-MM-DD).
*   `end_date` (query, string (date), optional): End date for the report period (YYYY-MM-DD).

**Responses**:
*   **200 OK**: Time entry summary report
    ```json
    {
      "user_id": 1,
      "user_name": "John Doe",
      "period": {
        "start_date": "2023-10-01",
        "end_date": "2023-10-31"
      },
      "total_hours": 160.50,
      "total_days_worked": 20,
      "average_hours_per_day": 8.02,
      "entries_by_location": [
        {
          "location_name": "Main Office",
          "hours": 160.50
        }
      ]
    }
    ```
*   **401 Unauthorized**: Unauthorized
    ```json
    {
      "detail": "Could not validate credentials",
      "message": "Unauthorized"
    }
    ```
*   **404 Not Found**: User not found
    ```json
    {
      "detail": "User not found",
      "message": "Not Found"
    }
    ```

### Health
Health check endpoint.

#### Health Check
`GET /health`
**Summary**: Health check endpoint
**Operation ID**: `health_check`

**Responses**:
*   **200 OK**: API is healthy
    ```json
    {
      "status": "healthy",
      "version": "1.0.0",
      "app_name": "Timekeeping System"
    }
    ```

### Root
Root endpoint.

#### Root
`GET /`
**Summary**: Root endpoint
**Operation ID**: `root`

**Responses**:
*   **200 OK**: Welcome message
    ```json
    {
      "message": "Timekeeping System API",
      "version": "1.0.0",
      "docs": "/api/docs"
    }
    ```

## Schemas

### UserRole
Role of the user.
**Type**: `string`
**Enum**: `admin`, `employee`

### LoginRequest
**Type**: `object`
**Required**: `email`, `password`
**Properties**:
*   `email` (string, email): Example: `user@example.com`
*   `password` (string, password): Example: `string`

### TokenResponse
**Type**: `object`
**Required**: `access_token`, `refresh_token`, `token_type`, `expires_in`
**Properties**:
*   `access_token` (string): Example: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`
*   `refresh_token` (string): Example: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`
*   `token_type` (string): Default: `bearer`, Example: `bearer`
*   `expires_in` (integer): Example: `3600`

### RefreshTokenRequest
**Type**: `object`
**Required**: `refresh_token`
**Properties**:
*   `refresh_token` (string): Example: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`

### UserBase
**Type**: `object`
**Required**: `email`, `first_name`, `last_name`
**Properties**:
*   `email` (string, email): Example: `john.doe@example.com`
*   `first_name` (string): Example: `John`
*   `last_name` (string): Example: `Doe`
*   `role` (UserRole): Default: `employee`

### UserCreate
**Type**: `object`
**All Of**: `UserBase`
**Required**: `password`
**Properties**:
*   `password` (string, password): Example: `password123`

### UserUpdate
**Type**: `object`
**Properties**:
*   `first_name` (string): Example: `Jonathan`
*   `last_name` (string): Example: `Smith`
*   `role` (UserRole)
*   `is_active` (boolean)

### UserResponse
**Type**: `object`
**All Of**: `UserBase`
**Required**: `id`, `is_active`, `created_at`, `updated_at`
**Properties**:
*   `id` (integer): Example: `1`
*   `is_active` (boolean): Example: `true`
*   `created_at` (string, date-time)
*   `updated_at` (string, date-time)

### UsersListResponse
**Type**: `object`
**Required**: `users`, `total`, `page`, `limit`
**Properties**:
*   `users` (array of UserResponse)
*   `total` (integer): Example: `10`
*   `page` (integer): Example: `1`
*   `limit` (integer): Example: `20`

### LocationBase
**Type**: `object`
**Required**: `name`, `latitude`, `longitude`
**Properties**:
*   `name` (string): Example: `Main Office`
*   `address` (string, nullable): Example: `123 Main St`
*   `latitude` (number, float): Minimum: -90, Maximum: 90, Example: `40.7128`
*   `longitude` (number, float): Minimum: -180, Maximum: 180, Example: `-74.0060`
*   `radius_meters` (integer): Minimum: 10, Maximum: 1000, Default: 50, Example: `50`

### LocationCreate
**Type**: `object`
**All Of**: `LocationBase`

### LocationUpdate
**Type**: `object`
**Properties**:
*   `name` (string): Example: `New Main Office Name`
*   `address` (string, nullable): Example: `456 New Address`
*   `latitude` (number, float): Minimum: -90, Maximum: 90, Example: `40.7130`
*   `longitude` (number, float): Minimum: -180, Maximum: 180, Example: `-74.0062`
*   `radius_meters` (integer): Minimum: 10, Maximum: 1000, Example: `60`
*   `is_active` (boolean)

### LocationResponse
**Type**: `object`
**All Of**: `LocationBase`
**Required**: `id`, `is_active`, `created_at`, `updated_at`
**Properties**:
*   `id` (integer): Example: `1`
*   `is_active` (boolean): Example: `true`
*   `created_at` (string, date-time)
*   `updated_at` (string, date-time)

### LocationsListResponse
**Type**: `object`
**Required**: `locations`
**Properties**:
*   `locations` (array of LocationResponse)

### ClockInRequest
**Type**: `object`
**Required**: `qr_code_data`, `latitude`, `longitude`, `timestamp`
**Properties**:
*   `qr_code_data` (string): Example: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`
*   `latitude` (number, float): Minimum: -90, Maximum: 90, Example: `40.7128`
*   `longitude` (number, float): Minimum: -180, Maximum: 180, Example: `-74.0060`
*   `timestamp` (string, date-time): Example: `2023-10-27T09:00:00Z`

### ClockOutRequest
**Type**: `object`
**Required**: `qr_code_data`, `latitude`, `longitude`, `timestamp`
**Properties**:
*   `qr_code_data` (string): Example: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`
*   `latitude` (number, float): Minimum: -90, Maximum: 90, Example: `40.7128`
*   `longitude` (number, float): Minimum: -180, Maximum: 180, Example: `-74.0060`
*   `timestamp` (string, date-time): Example: `2023-10-27T17:00:00Z`
*   `notes` (string, nullable): Example: `Finished daily tasks.`

### LocationInfo
**Type**: `object`
**Required**: `id`, `name`
**Properties**:
*   `id` (integer): Example: `1`
*   `name` (string): Example: `Main Office`

### UserInfo
**Type**: `object`
**Required**: `id`, `first_name`, `last_name`
**Properties**:
*   `id` (integer): Example: `1`
*   `first_name` (string): Example: `John`
*   `last_name` (string): Example: `Doe`

### TimeEntryResponse
**Type**: `object`
**Required**: `id`, `user_id`, `location_id`, `clock_in_time`, `created_at`
**Properties**:
*   `id` (integer): Example: `1`
*   `user_id` (integer): Example: `1`
*   `location_id` (integer): Example: `1`
*   `clock_in_time` (string, date-time): Example: `2023-10-27T09:00:00Z`
*   `clock_out_time` (string, date-time, nullable): Example: `2023-10-27T17:00:00Z`
*   `total_hours` (number, float, nullable): Example: `8.00`
*   `notes` (string, nullable): Example: `Daily work`
*   `created_at` (string, date-time)

### TimeEntryDetailResponse
**Type**: `object`
**All Of**: `TimeEntryResponse`
**Required**: `user`, `location`, `clock_in_latitude`, `clock_in_longitude`
**Properties**:
*   `user` (UserInfo)
*   `location` (LocationInfo)
*   `clock_in_latitude` (number, float): Example: `40.7128`
*   `clock_in_longitude` (number, float): Example: `-74.0060`
*   `clock_out_latitude` (number, float, nullable): Example: `40.7129`
*   `clock_out_longitude` (number, float, nullable): Example: `-74.0061`

### ClockInResponse
**Type**: `object`
**Required**: `id`, `user_id`, `location`, `clock_in_time`, `status`
**Properties**:
*   `id` (integer): Example: `1`
*   `user_id` (integer): Example: `1`
*   `location` (LocationInfo)
*   `clock_in_time` (string, date-time): Example: `2023-10-27T09:00:00Z`
*   `status` (string): Example: `clocked_in`

### ClockOutResponse
**Type**: `object`
**Required**: `id`, `clock_in_time`, `clock_out_time`, `total_hours`, `status`
**Properties**:
*   `id` (integer): Example: `1`
*   `clock_in_time` (string, date-time): Example: `2023-10-27T09:00:00Z`
*   `clock_out_time` (string, date-time): Example: `2023-10-27T17:00:00Z`
*   `total_hours` (number, float): Example: `8.00`
*   `status` (string): Example: `clocked_out`

### CurrentTimeEntryResponse
**Type**: `object`
**Required**: `id`, `location`, `clock_in_time`, `status`
**Properties**:
*   `id` (integer): Example: `1`
*   `location` (LocationInfo)
*   `clock_in_time` (string, date-time): Example: `2023-10-27T09:00:00Z`
*   `status` (string): Example: `clocked_in`

### TimeEntriesListResponse
**Type**: `object`
**Required**: `entries`, `total`, `page`, `limit`
**Properties**:
*   `entries` (array of TimeEntryDetailResponse)
*   `total` (integer): Example: `100`
*   `page` (integer): Example: `1`
*   `limit` (integer): Example: `20`

### LocationSummary
**Type**: `object`
**Required**: `location_name`, `hours`
**Properties**:
*   `location_name` (string): Example: `Main Office`
*   `hours` (number, float): Example: `160.50`

### ReportSummaryResponse
**Type**: `object`
**Required**: `user_id`, `user_name`, `period`, `total_hours`, `total_days_worked`, `average_hours_per_day`, `entries_by_location`
**Properties**:
*   `user_id` (integer): Example: `1`
*   `user_name` (string): Example: `John Doe`
*   `period` (object):
    *   `start_date` (string, date, nullable): Example: `2023-10-01`
    *   `end_date` (string, date, nullable): Example: `2023-10-31`
*   `total_hours` (number, float): Example: `160.50`
*   `total_days_worked` (integer): Example: `20`
*   `average_hours_per_day` (number, float): Example: `8.02`
*   `entries_by_location` (array of LocationSummary)

### ErrorResponse
**Type**: `object`
**Properties**:
*   `detail` (string): Example: `"Could not validate credentials"`
*   `message` (string): Example: `"Unauthorized"`

### ValidationErrorResponse
**Type**: `object`
**Properties**:
*   `detail` (array of object):
    *   `loc` (array of string)
    *   `msg` (string)
    *   `type` (string)
  Example:
    ```json
    [
      {
        "loc": [
          "body",
          "email"
        ],
        "msg": "value is not a valid email address",
        "type": "value_error.email"
      }
    ]
    ```
*   `message` (string): Example: `"Validation error"`
