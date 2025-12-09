DROP DATABASE IF EXISTS lungs_hospital;
CREATE DATABASE IF NOT EXISTS lungs_hospital;
USE lungs_hospital;


CREATE TABLE Hospitals (
    hospital_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    city VARCHAR(100),
    address VARCHAR(200),
    phone VARCHAR(20)
);

CREATE TABLE Departments (
    department_id INT AUTO_INCREMENT PRIMARY KEY,
    hospital_id INT,
    name VARCHAR(100),
    floor INT,
    FOREIGN KEY (hospital_id) REFERENCES Hospitals(hospital_id)
);

CREATE TABLE Doctors (
    doctor_id INT AUTO_INCREMENT PRIMARY KEY,
    department_id INT,
    full_name VARCHAR(100),
    specialization VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    FOREIGN KEY (department_id) REFERENCES Departments(department_id)
);

CREATE TABLE Patients (
    patient_id INT AUTO_INCREMENT PRIMARY KEY,
    hospital_id INT,
    full_name VARCHAR(100),
    gender ENUM('M','F'),
    birth_date DATE,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    FOREIGN KEY (hospital_id) REFERENCES Hospitals(hospital_id)
);

CREATE TABLE Trackers (
    tracker_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    device_name VARCHAR(100),
    serial_number VARCHAR(50),
    FOREIGN KEY (patient_id) REFERENCES Patients(patient_id)
);

CREATE TABLE Health_Records (
    record_id INT AUTO_INCREMENT PRIMARY KEY,
    tracker_id INT,
    record_date DATETIME,
    systolic INT,
    diastolic INT,
    temperature DECIMAL(4,1),
    heartbeat INT,
    FOREIGN KEY (tracker_id) REFERENCES Trackers(tracker_id),
    INDEX idx_record_date (record_date)
);

CREATE TABLE Consultations (
    consultation_id INT AUTO_INCREMENT PRIMARY KEY,
    doctor_id INT,
    patient_id INT,
    consultation_date DATETIME,
    diagnosis VARCHAR(200),
    notes TEXT,
    FOREIGN KEY (doctor_id) REFERENCES Doctors(doctor_id),
    FOREIGN KEY (patient_id) REFERENCES Patients(patient_id),
    INDEX idx_consultation_date (consultation_date)
);

CREATE TABLE Medications (
    medication_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    form VARCHAR(50),
    dosage VARCHAR(50)
);

CREATE TABLE Prescriptions (
    prescription_id INT AUTO_INCREMENT PRIMARY KEY,
    consultation_id INT,
    medication_id INT,
    dose VARCHAR(50),
    duration_days INT,
    FOREIGN KEY (consultation_id) REFERENCES Consultations(consultation_id),
    FOREIGN KEY (medication_id) REFERENCES Medications(medication_id)
);

CREATE TABLE Appointments (
    appointment_id INT AUTO_INCREMENT PRIMARY KEY,
    doctor_id INT,
    patient_id INT,
    appointment_date DATETIME,
    purpose VARCHAR(200),
    FOREIGN KEY (doctor_id) REFERENCES Doctors(doctor_id),
    FOREIGN KEY (patient_id) REFERENCES Patients(patient_id),
    INDEX idx_appointment_date (appointment_date)
);

INSERT INTO Hospitals (name, city, address, phone) VALUES
('City Hospital', 'Kyiv', 'Main St 12', '380501112233'),
('Regional Clinic', 'Lviv', 'Freedom Sq 8', '380671234567'),
('Medical Center', 'Odesa', 'Sea St 15', '380931111222'),
('Central Hospital', 'Kharkiv', 'Peace Ave 21', '380961234555'),
('Private Health', 'Dnipro', 'Park Rd 3', '380951122334'),
('West Medical', 'Lutsk', 'Volia Ave 10', '380661122333'),
('Sunrise Clinic', 'Ternopil', 'Green St 9', '380931223344'),
('Healthy Life', 'Chernihiv', 'Victory Ave 5', '380991112233'),
('MedPro Center', 'Poltava', 'River Rd 2', '380931245678'),
('NovaMed', 'Sumy', 'Independence Sq 14', '380951223344');

INSERT INTO Departments (hospital_id, name, floor) VALUES
(1, 'Pulmonology', 2),
(1, 'Cardiology', 3),
(2, 'Diagnostics', 1),
(3, 'Therapy', 2),
(4, 'Intensive Care', 1),
(5, 'Endocrinology', 3),
(6, 'Neurology', 2),
(7, 'Surgery', 4),
(8, 'Rehabilitation', 1),
(9, 'Allergy', 2);

INSERT INTO Doctors (department_id, full_name, specialization, email, phone) VALUES
(1, 'Ivan Petrenko', 'Pulmonologist', 'ivan.petrenko@hospital.ua', '380501112233'),
(1, 'Olena Savchuk', 'Therapist', 'olena.savchuk@hospital.ua', '380671234567'),
(2, 'Mykola Rudenko', 'Cardiologist', 'mykola.rudenko@hospital.ua', '380931111222'),
(3, 'Iryna Kovalenko', 'Radiologist', 'iryna.kovalenko@hospital.ua', '380961234555'),
(4, 'Taras Hnatiuk', 'Reanimatologist', 'taras.hnatiuk@hospital.ua', '380951122334'),
(5, 'Svitlana Kravets', 'Endocrinologist', 'svitlana.kravets@hospital.ua', '380961112244'),
(6, 'Volodymyr Tkach', 'Neurologist', 'volodymyr.tkach@hospital.ua', '380671334455'),
(7, 'Yuliya Sydorenko', 'Surgeon', 'yuliya.sydorenko@hospital.ua', '380931445566'),
(8, 'Oleksandr Martyn', 'Rehab Specialist', 'oleksandr.martyn@hospital.ua', '380951334422'),
(9, 'Tetiana Poliak', 'Allergist', 'tetiana.poliak@hospital.ua', '380931667788');

INSERT INTO Patients (hospital_id, full_name, gender, birth_date, email, phone) VALUES
(1, 'Andriy Shevchenko', 'M', '1985-04-12', 'andriy.shevchenko@mail.com', '380501234567'),
(2, 'Oksana Melnyk', 'F', '1990-06-22', 'oksana.melnyk@mail.com', '380671111222'),
(3, 'Serhiy Bondar', 'M', '1978-01-30', 'serhiy.bondar@mail.com', '380931234555'),
(4, 'Kateryna Hrytsenko', 'F', '2000-11-14', 'kateryna.hrytsenko@mail.com', '380961112233'),
(5, 'Yuriy Tkachenko', 'M', '1995-03-08', 'yuriy.tkachenko@mail.com', '380951122333'),
(6, 'Nadiya Levchenko', 'F', '1988-09-15', 'nadiya.levchenko@mail.com', '380661234987'),
(7, 'Roman Ilchenko', 'M', '1975-12-20', 'roman.ilchenko@mail.com', '380931987654'),
(8, 'Olha Danylenko', 'F', '1999-07-05', 'olha.danylenko@mail.com', '380991234321'),
(9, 'Viktor Hlushko', 'M', '1983-05-09', 'viktor.hlushko@mail.com', '380931789654'),
(10, 'Sofia Bohdan', 'F', '2002-02-28', 'sofia.bohdan@mail.com', '380951987321');

INSERT INTO Trackers (patient_id, device_name, serial_number) VALUES
(1, 'SmartMed A1', 'SM12345'),
(2, 'MedTracker X', 'MT54321'),
(3, 'LungWatch', 'LW77777'),
(4, 'BioCare Mini', 'BC88888'),
(5, 'PulseSense', 'PS99999'),
(6, 'SmartMed A2', 'SM22222'),
(7, 'MedTrack Pro', 'MP33333'),
(8, 'LungMonitor', 'LM44444'),
(9, 'BioCheck', 'BC55555'),
(10, 'VitalSense', 'VS66666');

INSERT INTO Health_Records (tracker_id, record_date, systolic, diastolic, temperature, heartbeat) VALUES
(1, '2025-10-05 08:00:00', 150, 95, 37.0, 78),
(1, '2025-10-06 08:00:00', 145, 92, 36.9, 76),
(2, '2025-10-02 09:00:00', 130, 82, 37.0, 75),
(3, '2025-10-03 10:00:00', 140, 90, 37.2, 78),
(4, '2025-10-04 11:00:00', 125, 80, 36.8, 73),
(5, '2025-10-05 07:45:00', 150, 95, 37.0, 80),
(6, '2025-10-06 09:15:00', 120, 78, 36.7, 72),
(7, '2025-10-07 10:20:00', 138, 88, 36.9, 77),
(8, '2025-10-08 11:00:00', 132, 84, 36.8, 74),
(9, '2025-10-09 12:30:00', 142, 90, 37.1, 79);

INSERT INTO Consultations (doctor_id, patient_id, consultation_date, diagnosis, notes) VALUES
(1, 1, '2025-10-02 12:00:00', 'Bronchitis', 'Prescribed antibiotics'),
(2, 2, '2025-10-03 13:00:00', 'Fever', 'Rest and fluids'),
(3, 3, '2025-10-04 14:30:00', 'High BP', 'Monitor pressure'),
(4, 4, '2025-10-05 15:00:00', 'Pneumonia', 'Hospitalization advised'),
(5, 5, '2025-10-06 16:00:00', 'Asthma', 'Inhaler treatment'),
(6, 6, '2025-10-07 17:00:00', 'Thyroid issue', 'Hormone therapy suggested'),
(7, 7, '2025-10-08 11:30:00', 'Migraine', 'Pain management plan'),
(8, 8, '2025-10-09 10:15:00', 'Post-surgery check', 'Normal recovery'),
(9, 9, '2025-10-10 09:45:00', 'Allergy', 'Avoid triggers'),
(10, 10, '2025-10-11 10:00:00', 'Cold', 'Prescribed rest');

INSERT INTO Medications (name, form, dosage) VALUES
('Amoxicillin', 'Tablet', '500mg'),
('Paracetamol', 'Tablet', '500mg'),
('Lisinopril', 'Tablet', '10mg'),
('Ceftriaxone', 'Injection', '1g'),
('Salbutamol', 'Inhaler', '2mg'),
('Levothyroxine', 'Tablet', '50mcg'),
('Ibuprofen', 'Tablet', '200mg'),
('Loratadine', 'Tablet', '10mg'),
('Metformin', 'Tablet', '500mg'),
('Azithromycin', 'Tablet', '250mg');

INSERT INTO Prescriptions (consultation_id, medication_id, dose, duration_days) VALUES
(1, 1, '2 times/day', 7),
(2, 2, '3 times/day', 5),
(3, 3, '1 time/day', 10),
(4, 4, '1 time/day', 5),
(5, 5, 'as needed', 14),
(6, 6, '1 tablet/day', 30),
(7, 7, '2 tablets/day', 7),
(8, 8, '1 tablet/day', 10),
(9, 8, '1 tablet/day', 5),
(10, 9, '2 times/day', 7);

INSERT INTO Appointments (doctor_id, patient_id, appointment_date, purpose) VALUES
(1, 1, '2025-10-07 09:00:00', 'Follow-up'),
(2, 2, '2025-10-08 10:30:00', 'Check-up'),
(3, 3, '2025-10-09 11:00:00', 'BP review'),
(4, 4, '2025-10-10 12:15:00', 'Lung test'),
(5, 5, '2025-10-11 14:00:00', 'Asthma control'),
(6, 6, '2025-10-12 09:30:00', 'Hormone check'),
(7, 7, '2025-10-13 11:00:00', 'Headache review'),
(8, 8, '2025-10-14 10:00:00', 'Rehab progress'),
(9, 9, '2025-10-15 13:00:00', 'Allergy review'),
(10, 10, '2025-10-16 09:45:00', 'Cold follow-up');
