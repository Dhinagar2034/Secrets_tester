# dummy_secrets.py
# -----------------------------------------------------------
# This file contains intentionally fake secrets for testing
# secret-scanning tools such as Gitleaks or GitGuardian.
# None of these are real credentials.
# -----------------------------------------------------------

# AWS-style keys
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

# Google API keys
GOOGLE_API_KEY = "AIzaSyA-1234567890abcdefghiJKlmnopqrsTU"

# GitHub tokens
GITHUB_TOKEN = "ghp_1234567890abcdefghijklmnopqrstuvwxyzABCDE"

# Slack tokens
SLACK_BOT_TOKEN = "xoxb-123456789012-098765432109-abcdefghijklmnoprstuvwxyz"
SLACK_USER_TOKEN = "xoxp-098765432109-123456789012-abcdefghijklmnopqrstuvwx"

# Stripe API keys
STRIPE_SECRET_KEY = "sk_live_51H6XXXXXXQpVqE4XXXXXX0FevYQe8wQqA2"
STRIPE_PUBLIC_KEY = "pk_live_51H6XXXXXXQpVqE4XXXXXX0FevYQe8wQqA2"

# Azure keys
AZURE_CLIENT_SECRET = "12345678-ABCD-1234-ABCD-1234567890AB"
AZURE_SUBSCRIPTION_KEY = "abcd1234efgh5678ijkl9012mnop3456"

# JWT tokens (dummy)
JWT_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"

# OAuth tokens
OAUTH_ACCESS_TOKEN = "ya29.a0AfH6SMCEXAMPLE1234567890EXAMPLETOKEN"
OAUTH_REFRESH_TOKEN = "1//04EXAMPLEREFRESHTOKEN1234567890ABCDE"

# Database credentials
DB_USERNAME = "admin_user"
DB_PASSWORD = "p@ssw0rd123!"
DB_CONNECTION_STRING = "postgresql://admin_user:p@ssw0rd123!@localhost:5432/mydb"

# API keys for random services
TWILIO_AUTH_TOKEN = "1234567890abcdef1234567890abcdef"
SENDGRID_API_KEY = "SG.EXAMPLE1234567890abcdefghijklmnopqrstu"

# Custom app secrets
APP_SECRET = "super_secret_key_!@#_123"
ENCRYPTION_KEY = "e2b5d87c92a14d56973cc772f1b21a3f"
PRIVATE_KEY = """-----BEGIN PRIVATE KEY-----
MIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQDabcdefghijklmnopqrstuvwxyz
-----END PRIVATE KEY-----"""

AWS_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"


AZURE_CLIENT_SECRET = "12345678-ABCD-1234-ABCD-1234567990AB"
AZURE_SUBSCRIPTION_KEY = "abcd1234efgh8978ijkl9012mnop3456"

# Dummy comment with potential secret
# TODO: Replace 'sk_test_abcdef1234567890' before commit

# -----------------------------------------------------------
# End of dummy secret file
# -----------------------------------------------------------
