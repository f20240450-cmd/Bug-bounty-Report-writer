# Sample Bug Report — For Demo/Testing

Use this sample input to quickly test the app during your demo.

## Sample Input

**Target URL:** `https://testphp.vulnweb.com/listproducts.php?cat=1`

**Vulnerability Type:** SQL Injection

**Severity:** High

**Description:**
The `cat` parameter in `listproducts.php` is vulnerable to SQL injection.
Adding a single quote causes a MySQL error revealing the database version.
Using a UNION SELECT payload I was able to dump the `users` table containing
usernames and passwords.

**Impact:**
An unauthenticated attacker can extract all user credentials from the database
leading to full account takeover.

**Steps to Reproduce:**
1. Navigate to `https://testphp.vulnweb.com/listproducts.php?cat=1`
2. Change the URL to `?cat=1'`
3. Observe MySQL error in the page
4. Use payload: `?cat=1 UNION SELECT 1,username,password,4,5,6,7 FROM users--`
5. Usernames and passwords are displayed on the page

---

## Sample Input 2 — IDOR

**Target URL:** `https://testphp.vulnweb.com/userinfo.php?uid=1`

**Vulnerability Type:** IDOR (Broken Access Control)

**Severity:** High

**Description:**
The userinfo.php page exposes other users' personal information by simply
changing the uid parameter. No authorization check is performed.

**Impact:**
Any authenticated attacker can enumerate and access all user accounts
and their personal data.

**Steps to Reproduce:**
1. Log in to the application
2. Visit `/userinfo.php?uid=1`
3. Change uid to 2, 3, 4 etc.
4. Other users' private data is returned with no error

---

Use these as quick demos when presenting the project.
