# Deployment / Live Website Guide

## Important safety note
The app is a student prototype and has no login system. Do not publish it for public uploads or use real confidential logs. For a portfolio demo, use a controlled deployment with sample data only, or create a static screenshot/video demo.

## Before deploying
- Add authentication, rate limiting, robust CSV parsing, logging, and security review.
- Use a production WSGI server (not `app.run()`).
- Configure HTTPS and platform environment settings.
- Ensure uploaded files are not retained and sensitive output is not exposed.
- Review the hosting provider's current Python/Flask deployment instructions.

## Generic hosting steps
1. Create a GitHub repository and upload the project.
2. Choose a Python web host that supports Flask apps.
3. Follow that host's current Flask deployment guide to connect the repository.
4. Set the build/install command to install `requirements.txt`.
5. Configure the start command to use a production WSGI server after adding it to requirements and preparing a WSGI entry point.
6. Test the deployed version using fictional sample logs only.
7. Add the resulting public URL to your README and LinkedIn post.

Hosting providers change their free tiers and deployment settings frequently. Check current provider documentation before choosing a platform.
