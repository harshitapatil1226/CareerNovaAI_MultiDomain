CREATE DATABASE IF NOT EXISTS career_nova;
USE career_nova;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    password_hash VARCHAR(255),
    degree VARCHAR(100),
    branch VARCHAR(100),
    cgpa DECIMAL(4,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS domains (
    id INT AUTO_INCREMENT PRIMARY KEY,
    domain_key VARCHAR(50) UNIQUE NOT NULL,   -- e.g. 'it', 'medical', 'law'
    label VARCHAR(150) NOT NULL               -- e.g. 'Information Technology'
);

CREATE TABLE IF NOT EXISTS skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS careers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    domain_id INT NOT NULL,
    name VARCHAR(150) NOT NULL,
    UNIQUE KEY uniq_domain_career (domain_id, name),
    FOREIGN KEY (domain_id) REFERENCES domains(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS career_skills (
    career_id INT,
    skill_id INT,
    PRIMARY KEY (career_id, skill_id),
    FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE,
    FOREIGN KEY (skill_id) REFERENCES skills(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    domain_id INT,
    career VARCHAR(150),
    score DECIMAL(5,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (domain_id) REFERENCES domains(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS user_progress (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    skill_name VARCHAR(100),
    status ENUM('pending','learning','completed') DEFAULT 'pending',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Seed the 12 domains
INSERT IGNORE INTO domains (domain_key, label) VALUES
    ('it', 'Information Technology'),
    ('medical', 'Medical & Healthcare'),
    ('law', 'Law'),
    ('finance', 'Finance & Accounting'),
    ('government', 'Government & Civil Services'),
    ('design', 'Design & Creative Arts'),
    ('education', 'Education & Teaching'),
    ('engineering', 'Core Engineering'),
    ('agriculture', 'Agriculture & Food Science'),
    ('psychology', 'Psychology & Counseling'),
    ('media', 'Media, Journalism & Communication'),
    ('aviation', 'Aviation');
