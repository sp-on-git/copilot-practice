# function that checks a username and password against the users table in sqlite3
def check_login(username, password):
    import hashlib
    import hmac
    import sqlite3

    # Passwords must be stored as pbkdf2_sha256$iterations$salt$hash.
    # Never store or query for plaintext passwords.
    if not isinstance(username, str) or not isinstance(password, str):
        return False

    try:
        with sqlite3.connect('users.db') as conn:
            row = conn.execute(
                "SELECT password FROM users WHERE username = ?",
                (username,),
            ).fetchone()
    except sqlite3.Error:
        return False

    if row is None or not isinstance(row[0], str):
        return False

    try:
        algorithm, iterations, salt, expected_hash = row[0].split('$', 3)
        iterations = int(iterations)
        if algorithm != 'pbkdf2_sha256' or not 100_000 <= iterations <= 1_000_000:
            return False
        salt_bytes = bytes.fromhex(salt)
        expected_bytes = bytes.fromhex(expected_hash)
        if not salt_bytes or len(expected_bytes) != 32:
            return False
        actual_hash = hashlib.pbkdf2_hmac(
            'sha256', password.encode('utf-8'), salt_bytes, iterations
        )
        return hmac.compare_digest(actual_hash, expected_bytes)
    except (ValueError, TypeError):
        return False


def generate_example_user_records():
    """Generate five example (username, stored_password) records for tests."""
    import hashlib
    import os

    test_accounts = (
        ('alice', 'BlueRiver!27', 100_000, 16),
        ('bob.smith', 'correct-horse-battery-staple', 120_000, 20),
        ('carol_1985', 'P@ssw0rd#', 150_000, 16),
        ('dave', '夜空の星42', 200_000, 24),
        ('eve+qa', 'T3mporary!Value', 250_000, 16),
    )
    records = []

    for username, password, iterations, salt_length in test_accounts:
        salt = os.urandom(salt_length)
        password_hash = hashlib.pbkdf2_hmac(
            'sha256', password.encode('utf-8'), salt, iterations
        )
        stored_password = (
            f'pbkdf2_sha256${iterations}${salt.hex()}${password_hash.hex()}'
        )
        records.append((username, stored_password))

    return records


check = check_login('alice', 'BlueRiver!27')  # Example usage
print(f'Login check for alice: {check}')  # Should print True if correct

