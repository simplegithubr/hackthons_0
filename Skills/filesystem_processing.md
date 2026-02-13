# Filesystem Processing Skill

## Purpose

Automatically detect, process, and organize incoming files in the AI Employee system. This skill provides the foundation for autonomous file management and task intake.

## Trigger Condition

**Automatic Trigger:**
- New file appears in `Inbox/` directory
- Filesystem watcher detects the change within 5-second polling interval

**Manual Trigger:**
- Run `python Scripts/filesystem_watcher.py` to start monitoring

## Processing Steps

1. **Detection**
   - Watcher scans `Inbox/` directory every 5 seconds
   - Identifies new files (not previously processed)
   - Ignores hidden files (starting with `.`) and metadata files

2. **File Transfer**
   - Copies detected file from `Inbox/` to `Needs_Action/`
   - Preserves original file metadata (timestamps, permissions)
   - Original file remains in Inbox for reference

3. **Metadata Generation**
   - Creates `.meta.md` file alongside processed file
   - Records file information: size, timestamps, location
   - Initializes processing status fields
   - Adds placeholder for processing notes

4. **Logging**
   - Writes timestamped entry to daily log file
   - Records: detection time, file name, processing status
   - Captures any errors or exceptions

5. **State Tracking**
   - Marks file as processed to prevent duplicate handling
   - Maintains in-memory set of processed file paths

## Output Artifacts

### Primary Outputs
- **Processed File:** Copy in `Needs_Action/` directory
- **Metadata File:** `[filename].meta.md` with processing information
- **Log Entry:** Timestamped record in `Logs/watcher_YYYYMMDD.log`

### File Locations
```
Inbox/           → Original files (input)
Needs_Action/    → Processed files awaiting review
Logs/            → Daily watcher logs
```

## Error Handling

- File copy failures are logged but don't stop the watcher
- Metadata creation errors are logged; processing continues
- Watcher continues running even if individual files fail
- All exceptions are caught and logged with details

## Usage Examples

### Starting the Watcher
```bash
cd AI_Employee_Vault
python Scripts/filesystem_watcher.py
```

### Expected Output
```
AI Employee Filesystem Watcher
Vault: E:\hackthon_0\AI_Employee_Vault
Monitoring: E:\hackthon_0\AI_Employee_Vault\Inbox
--------------------------------------------------
[2026-02-12 18:49:00] Filesystem watcher initialized
[2026-02-12 18:49:00] Starting watcher loop (checking every 5s)
```

## Integration Points

- **Dashboard Updates:** Processed files should be reflected in Dashboard.md
- **Plan Generation:** Files in Needs_Action/ can trigger plan creation
- **Task Completion:** After processing, files move to Done/

## Future Enhancements

- File type-specific processing rules
- Priority detection based on filename patterns
- Automatic categorization and routing
- Integration with notification system

---

*Skill Type:* Autonomous Background Process
*Dependencies:* Python 3.13+, filesystem access
*Status:* Active (Bronze Tier)
