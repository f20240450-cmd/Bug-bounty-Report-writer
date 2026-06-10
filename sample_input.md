# Sample Bug Report — For Demo/Testing

Use this sample input to quickly test the app during your demo.

## Sample Input

**Target URL:** `https://example.com/api/users?id=1`

**Vulnerability Type:** SQL Injection

**Severity:** High

**Description:**
The `/api/users` endpoint accepts a user `id` parameter that is not sanitized.
By passing a single quote `'`, the application returns a raw MySQL error exposing
the database version. Using a UNION-based payload I was able to dump the `users`
table which contains usernames, hashed passwords, and email addresses.

**Impact:**
An unauthenticated attacker can extract the entire users database including
credentials and PII, leading to full account takeover and data breach.

**Steps to Reproduce:**
1. Open browser or Burp Suite
2. Navigate to `https://example.com/api/users?id=1'`
3. Observe MySQL error in response
4. Use payload: `?id=1 UNION SELECT username,password,email FROM users--`
5. User data is returned in the response body

---

Use this as a quick demo when presenting the project.
