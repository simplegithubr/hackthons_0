#!/usr/bin/env python3
"""
Reasoning Workflow for AI Employee System
Reads files from Needs_Action and generates intelligent processing plans.
"""

import os
from datetime import datetime
from pathlib import Path


class ReasoningWorkflow:
    """Intelligent plan generation for tasks in Needs_Action."""

    def __init__(self, vault_path):
        """Initialize reasoning workflow with vault path."""
        self.vault_path = Path(vault_path)
        self.needs_action_path = self.vault_path / "Needs_Action"
        self.plans_path = self.vault_path / "Plans"
        self.logs_path = self.vault_path / "Logs"

        # Ensure directories exist
        self.needs_action_path.mkdir(parents=True, exist_ok=True)
        self.plans_path.mkdir(parents=True, exist_ok=True)
        self.logs_path.mkdir(parents=True, exist_ok=True)

        # Initialize log file
        self.log_file = self.logs_path / f"reasoning_{datetime.now().strftime('%Y%m%d')}.log"
        self.log("Reasoning workflow initialized")

    def log(self, message):
        """Write log entry with timestamp."""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_entry = f"[{timestamp}] {message}\n"

        try:
            with open(self.log_file, 'a', encoding='utf-8') as f:
                f.write(log_entry)
            print(log_entry.strip())
        except Exception as e:
            print(f"Error writing to log: {e}")

    def analyze_file(self, file_path):
        """Analyze file and determine its characteristics."""
        try:
            file_stats = file_path.stat()
            file_size = file_stats.st_size
            file_ext = file_path.suffix.lower()

            # Try to read content
            content = ""
            is_text = False
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read(1000)  # Read first 1000 chars
                is_text = True
            except:
                is_text = False

            # Determine file type and characteristics
            file_type = "Unknown"
            if file_ext in ['.txt', '.md', '.log']:
                file_type = "Text Document"
            elif file_ext in ['.py', '.js', '.java', '.cpp', '.c', '.html', '.css']:
                file_type = "Source Code"
            elif file_ext in ['.json', '.xml', '.yaml', '.yml', '.csv']:
                file_type = "Data File"
            elif file_ext in ['.pdf', '.doc', '.docx']:
                file_type = "Document"
            elif file_ext in ['.jpg', '.png', '.gif', '.bmp']:
                file_type = "Image"
            elif file_size == 0:
                file_type = "Empty File"

            return {
                'filename': file_path.name,
                'size': file_size,
                'extension': file_ext,
                'type': file_type,
                'is_text': is_text,
                'content': content if is_text else "[Binary content]"
            }

        except Exception as e:
            self.log(f"Error analyzing {file_path.name}: {e}")
            return None

    def generate_reasoning_plan(self, file_info):
        """Generate intelligent plan based on file analysis."""
        filename = file_info['filename']
        file_type = file_info['type']
        size = file_info['size']
        content = file_info['content']

        # Reasoning logic
        reasoning = []
        actions = []

        # Analyze based on file type
        if file_type == "Empty File":
            reasoning.append("File is empty (0 bytes)")
            reasoning.append("Likely placeholder or incomplete upload")
            actions.append("Flag for human review")
            actions.append("Request clarification on intended use")
            priority = "Low"

        elif file_type == "Text Document":
            reasoning.append("Text document detected")
            if size < 100:
                reasoning.append("Very small file - may be a note or snippet")
                actions.append("Review content for context")
                actions.append("Determine if it's a task, note, or reference")
            else:
                reasoning.append("Standard text document")
                actions.append("Parse content for actionable items")
                actions.append("Extract key information")
            priority = "Normal"

        elif file_type == "Source Code":
            reasoning.append("Source code file detected")
            reasoning.append("May require code review or integration")
            actions.append("Analyze code structure")
            actions.append("Check for dependencies")
            actions.append("Determine integration requirements")
            priority = "High"

        elif file_type == "Data File":
            reasoning.append("Structured data file detected")
            reasoning.append("May contain configuration or dataset")
            actions.append("Validate data structure")
            actions.append("Check for required fields")
            actions.append("Determine data processing needs")
            priority = "Normal"

        else:
            reasoning.append(f"File type: {file_type}")
            reasoning.append("Standard processing workflow applies")
            actions.append("Review file content")
            actions.append("Determine appropriate handling")
            priority = "Normal"

        # Content-based reasoning
        if file_info['is_text'] and content:
            if 'TODO' in content.upper() or 'FIXME' in content.upper():
                reasoning.append("Contains TODO/FIXME markers - action items present")
                actions.append("Extract and prioritize action items")
                priority = "High"

            if 'urgent' in content.lower() or 'asap' in content.lower():
                reasoning.append("Urgent keywords detected")
                priority = "High"

        return {
            'reasoning': reasoning,
            'actions': actions,
            'priority': priority
        }

    def create_intelligent_plan(self, file_info, reasoning_result):
        """Create markdown plan file with reasoning."""
        try:
            filename = file_info['filename']
            plan_filename = f"REASONING_PLAN_{filename}.md"
            plan_path = self.plans_path / plan_filename

            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            # Build reasoning section
            reasoning_text = "\n".join([f"- {r}" for r in reasoning_result['reasoning']])
            actions_text = "\n".join([f"{i+1}. {a}" for i, a in enumerate(reasoning_result['actions'])])

            plan_content = f"""# Intelligent Processing Plan: {filename}

## File Analysis
- **Filename:** {filename}
- **Type:** {file_info['type']}
- **Size:** {file_info['size']} bytes
- **Extension:** {file_info['extension']}
- **Priority:** {reasoning_result['priority']}
- **Generated:** {timestamp}

## Content Preview
```
{file_info['content'][:300]}
```

## AI Reasoning
{reasoning_text}

## Recommended Actions
{actions_text}

## Processing Workflow

### Phase 1: Initial Review
- Open and examine file content
- Verify file integrity
- Identify any immediate issues

### Phase 2: Analysis
- Apply reasoning conclusions
- Determine processing requirements
- Identify dependencies or prerequisites

### Phase 3: Execution
- Execute recommended actions
- Document results
- Update metadata

### Phase 4: Completion
- Verify all actions completed
- Move to Done folder
- Update dashboard

## Notes
*Generated by AI Employee Reasoning Workflow*
*This plan was created using intelligent analysis of file characteristics and content*
"""

            with open(plan_path, 'w', encoding='utf-8') as f:
                f.write(plan_content)

            self.log(f"Created intelligent plan: {plan_filename}")
            return True

        except Exception as e:
            self.log(f"Error creating plan for {filename}: {e}")
            return False

    def process_needs_action(self):
        """Process all files in Needs_Action and generate plans."""
        try:
            self.log("=== Starting reasoning workflow ===")

            files_processed = 0
            for item in self.needs_action_path.iterdir():
                # Skip metadata files and hidden files
                if item.is_file() and not item.name.endswith('.meta.md') and not item.name.startswith('.'):
                    self.log(f"Analyzing: {item.name}")

                    # Analyze file
                    file_info = self.analyze_file(item)
                    if not file_info:
                        continue

                    # Generate reasoning
                    reasoning_result = self.generate_reasoning_plan(file_info)

                    # Create plan
                    self.create_intelligent_plan(file_info, reasoning_result)

                    files_processed += 1

            self.log(f"=== Reasoning workflow completed: {files_processed} files processed ===")

        except Exception as e:
            self.log(f"Error in reasoning workflow: {e}")


def main():
    """Main entry point."""
    # Get vault path (assumes script is in Scripts/ subdirectory)
    script_dir = Path(__file__).parent
    vault_path = script_dir.parent

    print(f"AI Employee Reasoning Workflow")
    print(f"Vault: {vault_path}")
    print(f"Analyzing: {vault_path / 'Needs_Action'}")
    print("-" * 50)

    workflow = ReasoningWorkflow(vault_path)
    workflow.process_needs_action()


if __name__ == "__main__":
    main()
