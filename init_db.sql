DROP TABLE IF EXISTS StreamLogs;
DROP TABLE IF EXISTS Tracks;
DROP TABLE IF EXISTS Users;

CREATE TABLE Users (
    user_id INT NOT NULL AUTO_INCREMENT,
    username VARCHAR(100) NOT NULL,
    registration_date DATE NOT NULL,
    subscription_type ENUM('free', 'premium', 'family') DEFAULT 'free',
    email VARCHAR(50) UNIQUE NOT NULL,
    PRIMARY KEY (user_id),
    INDEX idx_registration (registration_date),
    INDEX idx_subscription (subscription_type)
);

CREATE TABLE Tracks (
    track_id INT NOT NULL AUTO_INCREMENT,
    track_title VARCHAR(200) NOT NULL,
    artist_name VARCHAR(200) NOT NULL,
    genre VARCHAR(100),
    release_year INT,
    PRIMARY KEY (track_id),
    INDEX idx_artist (artist_name),
    INDEX idx_genre (genre)
);

CREATE TABLE StreamLogs (
    log_id INT NOT NULL AUTO_INCREMENT,
    user_id INT,
    track_id INT,
    timestamp DATETIME NOT NULL,
    playback_duration_sec INT NOT NULL,
    device_type VARCHAR(50) DEFAULT 'unknown',
    PRIMARY KEY (log_id),
    FOREIGN KEY (user_id) REFERENCES Users(user_id),
    FOREIGN KEY (track_id) REFERENCES Tracks(track_id),
    INDEX idx_user (user_id),
    INDEX idx_track (track_id),
    INDEX idx_timestamp (timestamp),
    INDEX idx_device (device_type),
    INDEX idx_duration (playback_duration_sec)
);

CREATE INDEX idx_user_time ON StreamLogs(user_id, timestamp);
CREATE INDEX idx_track_time ON StreamLogs(track_id, timestamp);