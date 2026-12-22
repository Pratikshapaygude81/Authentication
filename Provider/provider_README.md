# Provider App

## Overview
The Provider app manages doctor registration and doctor-specific information.

Each provider profile is connected to the CustomUser model in the Authentication app through a OneToOneField relationship.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/provider/providers/` | Registers a new doctor with authentication and provider-specific details. |
| GET | `/api/provider/providers/` | Retrieves only the authenticated doctor's profile. |
| GET | `/api/provider/providers/{id}/` | Retrieves the authenticated doctor's profile using its ID. |
| PUT | `/api/provider/providers/{id}/` | Updates all editable fields of the authenticated doctor's profile. |
| PATCH | `/api/provider/providers/{id}/` | Partially updates the authenticated doctor's profile. |
| DELETE | `/api/provider/providers/{id}/` | Deletes the authenticated doctor's profile. |

## Doctor Registration Fields

### Common User Information
- First name
- Last name
- Email
- Phone number
- Password
- Confirm password

### Doctor-Specific Information
- Specialization
- Qualification
- Years of experience
- Clinic address

## Access Control
- Doctors can access only their own profiles.
- Doctors cannot retrieve other doctors' records.
- Requests for another doctor's profile return 404 Not Found.
- Authentication is required for profile retrieval, update, and deletion.

## Database Relationship
- One provider profile belongs to one CustomUser.
- One CustomUser can have one provider profile.

## Technologies
- Django
- Django REST Framework
- PostgreSQL