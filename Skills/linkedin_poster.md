# Skill Name: LinkedIn Poster

## Purpose
Automatically generates and posts business updates to LinkedIn to maintain social media presence and generate sales leads. This skill transforms completed tasks and milestones into engaging LinkedIn posts, promoting the AI Employee system and business achievements.

## Trigger
**Automatic Trigger:**
- Can be called by Silver Scheduler (when configured)
- Runs periodically to post business updates

**Manual Trigger:**
```bash
cd Scripts
python linkedin_poster.py
```

**Custom Post:**
```bash
python linkedin_poster.py "Your custom post text here"
```

## Inputs
- **Source Directory:** `Needs_Action/` folder (scans for tasks to post about)
- **Task Information:** Task name, type, completion status
- **Custom Text:** Optional command-line argument for manual posts
- **Configuration:** LinkedIn API credentials from .env file

## Processing Logic

### Step 1: Credential Loading
- Loads LINKEDIN_ACCESS_TOKEN from environment
- Loads LINKEDIN_PERSON_URN from environment
- Checks if requests library is available
- Determines if API is fully configured

### Step 2: Task Discovery
- Scans Needs_Action folder for tasks
- Identifies tasks suitable for posting
- Limits to 1 post per run (anti-spam protection)

### Step 3: Content Generation
- Analyzes task information (name, type)
- Selects appropriate post template:
  - **Milestone:** "🎯 Milestone achieved: [task]"
  - **Update:** "📢 System Update: [task]"
  - **Achievement:** "✨ Achievement unlocked: [task]"
  - **General:** "🤖 AI Employee Update: [task]"
- Adds relevant hashtags (#AI #Automation #Innovation)
- Generates engaging, professional content

### Step 4: Post Preparation
- Creates LinkedIn API payload (UGC Post format)
- Sets author to person URN
- Configures visibility as PUBLIC
- Sets lifecycle state as PUBLISHED

### Step 5: API Request
- Sends POST request to LinkedIn API v2/ugcPosts
- Includes OAuth Bearer token in headers
- Sets proper content type and protocol version
- Handles API response

### Step 6: Result Logging
- Logs success with post ID
- Logs failure with status code and error message
- Records all activity in daily log file

## Outputs

### Primary Outputs
1. **LinkedIn Post:** Published to user's LinkedIn profile (when configured)
2. **Log Entry:** Detailed posting record in `Logs/linkedin_poster_YYYYMMDD.log`

### Post Format Example
```
🎯 Milestone achieved: Silver Tier Complete

Our AI Employee system continues to evolve and deliver results.

#AI #Automation #Innovation
```

### Log Output
- API configuration status
- Token and URN detection
- Post content preview
- API response (success/failure)
- Post ID (if successful)

## External Dependencies

### Required
- **LinkedIn API:** LinkedIn Marketing Developer Platform access
- **Access Token:** OAuth 2.0 access token with ugc_post permission
- **Person URN:** LinkedIn member identifier (urn:li:person:XXXXXXXXX)
- **Python Libraries:**
  - requests (HTTP client)
  - python-dotenv (environment variables)

### Configuration Files
- **.env:** Contains LinkedIn credentials
  ```
  LINKEDIN_ACCESS_TOKEN=your_token_here
  LINKEDIN_PERSON_URN=urn:li:person:XXXXXXXXX
  ```

### Setup Requirements
1. Create LinkedIn Developer App
2. Request access to Marketing Developer Platform
3. Complete OAuth 2.0 flow to get access token
4. Find your Person URN (from LinkedIn API)
5. Add credentials to .env file
6. See LINKEDIN_API_SETUP.md for detailed instructions

## Safety & Human Oversight

### Current Status: DRY RUN MODE
- **API Not Configured:** Runs in placeholder mode without credentials
- **No Actual Posting:** Logs "DRY RUN MODE - Post not actually sent"
- **Safe Testing:** Can test content generation without posting

### When Configured
- **Human Approval Recommended:** Consider manual review before posting
- **Rate Limiting:** Limited to 1 post per run (anti-spam)
- **Public Visibility:** Posts are PUBLIC by default
- **Brand Safety:** Generated content follows professional templates
- **Reversible:** Posts can be deleted manually from LinkedIn

### Safety Features
- Dry run mode by default
- Explicit API configuration required
- Rate limiting built-in
- Error handling prevents crashes
- All posts logged for audit

### Recommended Workflow
1. Generate post in dry run mode
2. Review log to see what would be posted
3. If approved, configure API and run again
4. Monitor LinkedIn for posted content

## Integration

### Upstream Dependencies
- **Needs_Action Folder:** Source of tasks to post about
- **Completed Tasks:** Milestones and achievements to celebrate

### Downstream Integrations
- **LinkedIn Platform:** External social media service
- **Sales Pipeline:** Posts generate business leads
- **Brand Awareness:** Maintains social media presence

### Coordination
- Can run independently or via Silver Scheduler
- Does not modify vault files (read-only)
- Operates in parallel with other skills
- Optional component (not required for core workflow)

### Workflow Integration
```
Needs_Action/tasks
    ↓ (scanned)
LinkedIn Poster Skill
    ↓ (generates content)
LinkedIn API
    ↓ (publishes)
LinkedIn Profile (public post)
    ↓ (generates)
Business Leads & Engagement
```

---

**Skill Type:** External Integration (Social Media)
**Status:** Ready (Silver Tier) - Requires API Configuration
**Execution Mode:** Periodic / On-Demand
**Performance:** ~2-3 seconds per post
**Setup Required:** LinkedIn Developer App and OAuth access token
**Business Impact:** Sales lead generation and brand awareness
