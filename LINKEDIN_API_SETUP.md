# LinkedIn API Setup Guide

This guide will help you set up LinkedIn API integration for automated posting.

## Prerequisites

- LinkedIn account
- Python with `requests` library installed (already done ✓)

## Step 1: Create a LinkedIn Developer App

1. Go to [LinkedIn Developers](https://www.linkedin.com/developers/)
2. Click "Create app"
3. Fill in the required information:
   - App name: "AI Employee Vault" (or your preferred name)
   - LinkedIn Page: Select your company page (or create one)
   - App logo: Upload a logo (optional)
   - Legal agreement: Check the box
4. Click "Create app"

## Step 2: Configure App Settings

1. In your app dashboard, go to the "Auth" tab
2. Note down your **Client ID** and **Client Secret**
3. Add redirect URLs:
   - Add: `http://localhost:8000/callback`
   - Add: `http://localhost:3000/callback`

## Step 3: Request API Access

1. Go to the "Products" tab in your app dashboard
2. Request access to "Share on LinkedIn" product
3. Wait for approval (usually instant for personal use)

## Step 4: Get Your Access Token

### Option A: Using LinkedIn OAuth 2.0 Flow (Recommended)

1. Generate authorization URL:
   ```
   https://www.linkedin.com/oauth/v2/authorization?response_type=code&client_id=YOUR_CLIENT_ID&redirect_uri=http://localhost:8000/callback&scope=w_member_social
   ```

2. Replace `YOUR_CLIENT_ID` with your actual Client ID
3. Open this URL in your browser
4. Authorize the app
5. You'll be redirected to a URL like: `http://localhost:8000/callback?code=AUTHORIZATION_CODE`
6. Copy the `AUTHORIZATION_CODE` from the URL

7. Exchange the code for an access token using curl or Postman:
   ```bash
   curl -X POST https://www.linkedin.com/oauth/v2/accessToken \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "grant_type=authorization_code" \
     -d "code=AUTHORIZATION_CODE" \
     -d "client_id=YOUR_CLIENT_ID" \
     -d "client_secret=YOUR_CLIENT_SECRET" \
     -d "redirect_uri=http://localhost:8000/callback"
   ```

8. The response will contain your `access_token`

### Option B: Using LinkedIn Developer Tools (Simpler for Testing)

1. Go to your app's "Auth" tab
2. Scroll to "OAuth 2.0 tools"
3. Click "Generate token" (if available)
4. Copy the generated access token

**Note:** Access tokens expire after 60 days. You'll need to refresh them periodically.

## Step 5: Get Your Person URN

Run this command with your access token:

```bash
curl -X GET https://api.linkedin.com/v2/me \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

The response will contain your Person URN in the format: `urn:li:person:XXXXXXXXXX`

## Step 6: Configure Your .env File

Open `E:\hackthon_0\AI_Employee_Vault\.env` and fill in your credentials:

```env
DEV_MODE=true
DRY_RUN=false
USER_NAME=Sagar
VAULT_PATH=E:\hackthon_0\AI_Employee_Vault

# LinkedIn API Configuration
LINKEDIN_CLIENT_ID=your_client_id_here
LINKEDIN_CLIENT_SECRET=your_client_secret_here
LINKEDIN_ACCESS_TOKEN=your_access_token_here
LINKEDIN_PERSON_URN=urn:li:person:your_person_id_here
```

**Important:** Set `DRY_RUN=false` to enable actual posting (or keep it `true` for testing)

## Step 7: Test the Integration

Run the LinkedIn poster with a test message:

```bash
cd E:\hackthon_0\AI_Employee_Vault\Scripts
python linkedin_poster.py "Test post from AI Employee Vault"
```

If configured correctly, this will post to your LinkedIn profile.

## Troubleshooting

### Error: "Invalid access token"
- Your token may have expired (60-day limit)
- Generate a new access token following Step 4

### Error: "Insufficient permissions"
- Make sure "Share on LinkedIn" product is approved
- Check that your token has `w_member_social` scope

### Error: "Invalid Person URN"
- Verify your Person URN format: `urn:li:person:XXXXXXXXXX`
- Re-fetch using the API call in Step 5

### Posts not appearing
- Check your LinkedIn profile's activity
- Verify the API response shows status code 201
- Check the log file: `Logs/linkedin_poster_YYYYMMDD.log`

## Security Notes

- Never commit your `.env` file to version control
- Keep your Client Secret and Access Token private
- Rotate tokens regularly
- Use environment variables for production deployments

## API Rate Limits

LinkedIn API has rate limits:
- 100 posts per day per user
- Respect the limits to avoid being throttled

## Next Steps

Once configured, you can:
- Post directly: `python linkedin_poster.py "Your message here"`
- Integrate with your workflow automation
- Schedule posts using the scheduler system

For more information, visit [LinkedIn API Documentation](https://docs.microsoft.com/en-us/linkedin/)
