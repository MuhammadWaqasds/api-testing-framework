# Defect Log — REST API Testing Framework

> Defects discovered during API test execution against https://gorest.co.in/public/v2

---

## DEF-01 | POST /users with duplicate email returns 422 without clear field reference

**Severity:** High  
**Status:** Open  
**Endpoint:** POST /users  
**Test:** TC-US-07

### Steps to Reproduce
1. Create a user with email `test@example.com` (201 returned)
2. POST again with the same email

### Expected Result
`422 Unprocessable Entity` with body: `[{ "field": "email", "message": "has already been taken" }]`

### Actual Result
422 is returned but field reference is missing in some API versions, making it hard to show users which field failed.

---

## DEF-02 | GET /users?page=0 returns page 1 instead of an error

**Severity:** Medium  
**Status:** Open  
**Endpoint:** GET /users  
**Test:** TC-US-12 (exploratory)

### Steps to Reproduce
1. Send `GET /users?page=0`

### Expected Result
400 Bad Request — page 0 is not a valid page number.

### Actual Result
API silently returns page 1 results as if `page=0` were valid.

### Impact
Ambiguous API behaviour — clients passing 0-indexed pages may not realise they're getting page 1.

---

## DEF-03 | DELETE /users/:id returns 204 with empty body (no confirmation)

**Severity:** Low  
**Status:** Closed (by design per HTTP spec)  
**Endpoint:** DELETE /users/:id

### Notes
HTTP 204 No Content is correct per spec. Closed as by-design. However, a 200 with `{ "message": "User deleted successfully" }` would improve client-side feedback.

---

## DEF-04 | PATCH /users/:id allows setting empty string as name

**Severity:** Medium  
**Status:** Open  
**Endpoint:** PATCH /users/:id

### Steps to Reproduce
1. Create a valid user
2. PATCH with `{ "name": "" }`

### Expected Result
422 — name cannot be empty.

### Actual Result
200 returned and user's name is set to empty string `""`.

---

## DEF-05 | GET /users returns inconsistent field ordering across paginated pages

**Severity:** Low  
**Status:** Open  
**Endpoint:** GET /users?page=N

### Notes
Fields in user objects appear in different orders across pages (e.g., `id` appears after `email` on page 3 but before on page 1). While functionally harmless, it suggests inconsistent serialisation.

---

*Defect log maintained by Waqas Waseem | API Testing Framework project*
