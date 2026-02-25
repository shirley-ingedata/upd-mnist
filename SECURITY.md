# Security Policy

## Data Handling
- This repository does NOT store any sensitive or raw dataset files.
- All dataset files (like MNIST UPD files) are generated locally using the scripts provided.
- Do NOT commit any binary datasets, credentials, or secrets to Git.

## Reporting Security Issues
- If you discover a security vulnerability in this repository, please report it responsibly:
  - Do not create a public issue
  - Send an email to the project maintainer (e.g., example@company.com)
- We will respond promptly and fix the issue as quickly as possible.

## Best Practices for Contributors
- Always use `.gitignore` to exclude sensitive data.
- Use environment variables or `.env` files for credentials (never hardcode).
- Review scripts before committing to ensure no secrets are exposed.
