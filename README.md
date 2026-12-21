# Authentication Module

This module contains the complete implementation of the authentication system using Django REST Framework and JWT authentication.

## Features

- **User Registration:** Allows new users to register by providing their required details.
- **User Login:** Authenticates users using their email and password.
- **OTP Verification:** Provides an additional layer of security by verifying users through a One-Time Password (OTP).
- **Profile Picture Upload:** Allows users to upload and manage their profile pictures.
- **User Logout:** Allows authenticated users to log out by invalidating their refresh token.

## Technologies Used

- Python
- Django
- Django REST Framework
- PostgreSQL
- Simple JWT
- Redis
- Swagger / drf-spectacular

## API Documentation

Swagger UI is available for exploring and testing the authentication APIs.

```text
http://127.0.0.1:8000/api/docs/
```

## Authentication Flow

1. User registers with the required details.
2. User logs in using email and password.
3. An OTP verification challenge is generated.
4. User verifies the OTP using the challenge ID.
5. JWT access and refresh tokens are issued after successful verification.
6. Authenticated users can upload their profile picture.
7. Users can log out using the logout endpoint.

