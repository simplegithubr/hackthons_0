#!/usr/bin/env node
/**
 * Mock Email Server for AI Employee Vault
 * Dry-run mode only - logs email operations without sending real emails
 */

const fs = require('fs');
const path = require('path');

class MockEmailServer {
  constructor() {
    this.dryRun = process.env.DRY_RUN === 'true';
    this.logOnly = process.env.LOG_ONLY === 'true';
    this.logFile = path.join(__dirname, '..', 'Logs', `email_mock_${this.getDateString()}.log`);

    this.log('Mock Email Server initialized');
    this.log(`Mode: ${this.dryRun ? 'DRY-RUN' : 'LIVE'} (currently only dry-run supported)`);
  }

  getDateString() {
    const now = new Date();
    return now.toISOString().split('T')[0].replace(/-/g, '');
  }

  getTimestamp() {
    return new Date().toISOString();
  }

  log(message) {
    const logEntry = `[${this.getTimestamp()}] ${message}\n`;

    try {
      fs.appendFileSync(this.logFile, logEntry);
      console.log(logEntry.trim());
    } catch (error) {
      console.error(`Error writing to log: ${error.message}`);
    }
  }

  sendEmail(to, subject, body) {
    this.log('=== EMAIL OPERATION (DRY-RUN) ===');
    this.log(`To: ${to}`);
    this.log(`Subject: ${subject}`);
    this.log(`Body: ${body.substring(0, 100)}...`);
    this.log('Status: NOT SENT (dry-run mode)');
    this.log('===================================');

    return {
      success: true,
      dryRun: true,
      message: 'Email logged but not sent (dry-run mode)'
    };
  }

  handleMCPRequest(request) {
    this.log(`MCP Request received: ${JSON.stringify(request)}`);

    // Mock MCP protocol response
    return {
      jsonrpc: '2.0',
      id: request.id,
      result: {
        success: true,
        dryRun: true,
        message: 'Mock email server - dry-run mode only'
      }
    };
  }

  start() {
    this.log('Mock Email Server started');
    this.log('Listening for MCP requests...');
    this.log('NOTE: This is a placeholder - no real emails will be sent');

    // Keep process alive
    setInterval(() => {
      // Heartbeat
    }, 60000);
  }
}

// Start server
const server = new MockEmailServer();
server.start();

// Handle process termination
process.on('SIGINT', () => {
  server.log('Mock Email Server shutting down');
  process.exit(0);
});
