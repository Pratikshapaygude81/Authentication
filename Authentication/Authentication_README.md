# Authentication App

## Overview
The Authentication app manages user authentication, OTP verification, JWT token management, profile uploads, and logout.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/login/` | Authenticates a registered patient or doctor using email and password. |
| POST | `/api/verify-otp/` | Verifies the OTP using the challenge ID and provides authentication tokens after successful verification. |
| POST | `/api/logout/` | Logs out the authenticated user by blacklisting the refresh token. |
| PATCH | `/api/profile/upload/` | Uploads or updates the profile picture, resume, first name, and last name of the authenticated user. |

## Features
- Custom user model.
- Email-based authentication.
- Password hashing.
- OTP-based two-factor authentication.
- Redis-based OTP storage and expiry.
- JWT access and refresh tokens.
- Token blacklisting during logout.
- Profile picture and resume upload.

## Authentication
Protected endpoints require a valid JWT access token.

## Technologies
- Django
- Django REST Framework
- SimpleJWT
- Redis
- PostgreSQL
- drf-spectacular