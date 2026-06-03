CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS scans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    files_scanned INTEGER DEFAULT 0,
    leaks_found INTEGER DEFAULT 0,
    risk_score REAL DEFAULT 0.0,
    status TEXT DEFAULT 'Completed'
);
CREATE TABLE IF NOT EXISTS leaks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id INTEGER NOT NULL,
    file_path TEXT NOT NULL,
    line_number INTEGER NOT NULL,
    leak_type TEXT NOT NULL,
    matched_content TEXT NOT NULL,
    risk_level TEXT NOT NULL,
    remediation TEXT,
    FOREIGN KEY(scan_id) REFERENCES scans(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS rules (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    description TEXT,
    pattern_regex TEXT NOT NULL,
    risk_level TEXT DEFAULT 'High',
    is_active INTEGER DEFAULT 1
);
CREATE TABLE IF NOT EXISTS settings (
    key TEXT PRIMARY KEY,
    value TEXT
);
-- Insert Default Rules
INSERT OR IGNORE INTO rules (name, description, pattern_regex, risk_level, is_active) VALUES
('AWS Access Key', 'Amazon Web Services Access Key ID', '(?i)(A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|ASIP|ASCA|ASIA)[A-Z0-9]{16}', 'Critical', 1),
('AWS Secret Access Key', 'Amazon Web Services Secret Key', '(?i)aws(.{0,20})?[''"]([0-9a-zA-Z\/+]{40})[''"]', 'Critical', 1),
('GitHub PAT', 'GitHub Personal Access Token', 'ghp_[a-zA-Z0-9]{36}|github_pat_[a-zA-Z0-9]{22}_[a-zA-Z0-9]{59}', 'Critical', 1),
('Google API Key', 'Google Cloud Platform API Key', 'AIza[0-9A-Za-z-_]{35}', 'High', 1),
('Slack Webhook', 'Slack Incoming Webhook URL', 'https:\/\/hooks\.slack\.com\/services\/T[a-zA-Z0-9_]{8}\/B[a-zA-Z0-9_]{8}\/[a-zA-Z0-9_]{24}', 'Critical', 1),
('Credit Card Number', 'Standard Credit Card patterns (Visa, Mastercard, Amex, Discover)', '\b(?:4[0-9]{12}(?:[0-9]{3})?|5[1-5][0-9]{14}|6(?:011|5[0-9][0-9])[0-9]{12}|3[47][0-9]{13}|3(?:0[0-5]|[68][0-9])[0-9]{11}|(?:2131|1800|35\d{3})\d{11})\b', 'High', 1),
('US Social Security Number', 'United States Personal Identity Number', '\b\d{3}-\d{2}-\d{4}\b', 'High', 1),
('RSA Private Key', 'RSA / OpenSSH Cryptographic Private Key', '-----BEGIN (RSA |EC |DSA |OPENSSH )?PRIVATE KEY-----', 'Critical', 1),
('Database Connection String', 'Database credentials inside a URI (PostgreSQL, MySQL, MongoDB)', '\b(postgresql|mongodb|mongodb\+srv|mysql|oracle|mssql):\/\/([^:\s]+):([^@\s]+)@([^\s\/?#]+)', 'Critical', 1),
('Generic Secret or Password', 'Hardcoded secret or password variables in code', '(?i)(password|passwd|secret|api_key|apikey|private_key|token|auth_token|client_secret)\s*[:=]\s*[''"]([^''"\s]{8,})[''"]', 'Medium', 1);
-- Insert Default Settings
INSERT OR IGNORE INTO settings (key, value) VALUES
('alert_email', 'security-alerts@company.local'),
('enable_notifications', 'true'),
('min_alert_level', 'High'),
('smtp_server', 'smtp.mailtrap.io'),
('smtp_port', '2525'),
('smtp_user', 'mock_user'),
('smtp_pass', 'mock_pass');
