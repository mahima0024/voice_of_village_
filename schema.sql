
CREATE DATABASE IF NOT EXISTS voice_of_village CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE voice_of_village;
CREATE TABLE IF NOT EXISTS residents(id INT AUTO_INCREMENT PRIMARY KEY,name VARCHAR(120),mobile VARCHAR(20),village VARCHAR(120),created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS complaints(id INT AUTO_INCREMENT PRIMARY KEY,complaint_id VARCHAR(24) UNIQUE,resident VARCHAR(120),category VARCHAR(40),description TEXT,location VARCHAR(255),latitude DECIMAL(10,7),longitude DECIMAL(10,7),attachment VARCHAR(255),status ENUM('Pending','Processing','Resolved') DEFAULT 'Pending',created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS announcements(id INT AUTO_INCREMENT PRIMARY KEY,title VARCHAR(200),message TEXT,event_date DATE NULL,created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS polls(id INT AUTO_INCREMENT PRIMARY KEY,issue VARCHAR(200),votes INT DEFAULT 0);
INSERT INTO polls(issue,votes) SELECT 'Repair damaged village roads',8 WHERE NOT EXISTS(SELECT 1 FROM polls WHERE issue='Repair damaged village roads');
INSERT INTO polls(issue,votes) SELECT 'Improve drinking water supply',12 WHERE NOT EXISTS(SELECT 1 FROM polls WHERE issue='Improve drinking water supply');
INSERT INTO polls(issue,votes) SELECT 'Install and repair streetlights',5 WHERE NOT EXISTS(SELECT 1 FROM polls WHERE issue='Install and repair streetlights');
INSERT INTO polls(issue,votes) SELECT 'Improve garbage collection',7 WHERE NOT EXISTS(SELECT 1 FROM polls WHERE issue='Improve garbage collection');
