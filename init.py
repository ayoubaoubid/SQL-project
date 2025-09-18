import sqlite3

# Connexion à la base SQLite
conn = sqlite3.connect('hoteldb2025.db')
cursor = conn.cursor()

# Création des tables
cursor.execute('''
CREATE TABLE IF NOT EXISTS Hotel (
    id INTEGER PRIMARY KEY,
    ville TEXT,
    pays TEXT,
    code_postal INTEGER
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Client (
    id INTEGER PRIMARY KEY,
    adresse TEXT,
    ville TEXT,
    code_postal INTEGER,
    email TEXT,
    telephone TEXT,
    nom_complet TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Prestation (
    id INTEGER PRIMARY KEY,
    prix REAL,
    designation TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS TypeChambre (
    id INTEGER PRIMARY KEY,
    type TEXT,
    prix REAL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Chambre (
    id INTEGER PRIMARY KEY,
    numero INTEGER,
    etage INTEGER,
    balcon INTEGER,
    type_id INTEGER,
    hotel_id INTEGER,
    FOREIGN KEY (type_id) REFERENCES TypeChambre(id),
    FOREIGN KEY (hotel_id) REFERENCES Hotel(id)
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Reservation (
    id INTEGER PRIMARY KEY,
    date_debut TEXT,
    date_fin TEXT,
    client_id INTEGER,
    FOREIGN KEY (client_id) REFERENCES Client(id)
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Evaluation (
    id INTEGER PRIMARY KEY,
    date_evaluation TEXT,
    note INTEGER,
    commentaire TEXT,
    client_id INTEGER,
    FOREIGN KEY (client_id) REFERENCES Client(id)
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS Reservation_Chambre (
    reservation_id INTEGER,
    chambre_id INTEGER,
    PRIMARY KEY (reservation_id, chambre_id),
    FOREIGN KEY (reservation_id) REFERENCES Reservation(id),
    FOREIGN KEY (chambre_id) REFERENCES Chambre(id)
)
''')

# Insertion des données
cursor.executescript('''
-- Hôtels
INSERT OR IGNORE INTO Hotel VALUES (1, 'Paris', 'France', 75001);
INSERT OR IGNORE INTO Hotel VALUES (2, 'Lyon', 'France', 69002);

-- Clients
INSERT OR IGNORE INTO Client VALUES (1, '12 Rue de Paris', 'Paris', 75001, 'jean.dupont@email.fr', '0612345678', 'Jean Dupont');
INSERT OR IGNORE INTO Client VALUES (2, '5 Avenue Victor Hugo', 'Lyon', 69002, 'marie.leroy@email.fr', '0623456789', 'Marie Leroy');
INSERT OR IGNORE INTO Client VALUES (3, '8 Boulevard Saint-Michel', 'Marseille', 13005, 'paul.moreau@email.fr', '0634567890', 'Paul Moreau');
INSERT OR IGNORE INTO Client VALUES (4, '27 Rue Nationale', 'Lille', 59800, 'lucie.martin@email.fr', '0645678901', 'Lucie Martin');
INSERT OR IGNORE INTO Client VALUES (5, '3 Rue des Fleurs', 'Nice', 06000, 'emma.giraud@email.fr', '0656789012', 'Emma Giraud');

-- Prestations
INSERT OR IGNORE INTO Prestation VALUES (1, 15.0, 'Petit-déjeuner');
INSERT OR IGNORE INTO Prestation VALUES (2, 30.0, 'Navette aéroport');
INSERT OR IGNORE INTO Prestation VALUES (3, 0.0, 'Wi-Fi gratuit');
INSERT OR IGNORE INTO Prestation VALUES (4, 50.0, 'Spa et bien-être');
INSERT OR IGNORE INTO Prestation VALUES (5, 20.0, 'Parking sécurisé');

-- Types de chambres
INSERT OR IGNORE INTO TypeChambre VALUES (1, 'Simple', 80.0);
INSERT OR IGNORE INTO TypeChambre VALUES (2, 'Double', 120.0);

-- Chambres
INSERT OR IGNORE INTO Chambre VALUES (1, 201, 2, 0, 1, 1);
INSERT OR IGNORE INTO Chambre VALUES (2, 502, 5, 1, 1, 2);
INSERT OR IGNORE INTO Chambre VALUES (3, 305, 3, 0, 2, 1);
INSERT OR IGNORE INTO Chambre VALUES (4, 410, 4, 0, 2, 2);
INSERT OR IGNORE INTO Chambre VALUES (5, 104, 1, 1, 2, 2);
INSERT OR IGNORE INTO Chambre VALUES (6, 202, 2, 0, 1, 1);
INSERT OR IGNORE INTO Chambre VALUES (7, 307, 3, 1, 1, 2);
INSERT OR IGNORE INTO Chambre VALUES (8, 101, 1, 0, 1, 1);

-- Réservations
INSERT OR IGNORE INTO Reservation VALUES (1, '2025-06-15', '2025-06-18', 1);
INSERT OR IGNORE INTO Reservation VALUES (2, '2025-07-01', '2025-07-05', 2);
INSERT OR IGNORE INTO Reservation VALUES (3, '2025-08-10', '2025-08-14', 3);
INSERT OR IGNORE INTO Reservation VALUES (4, '2025-09-05', '2025-09-07', 4);
INSERT OR IGNORE INTO Reservation VALUES (5, '2025-09-20', '2025-09-25', 5);
INSERT OR IGNORE INTO Reservation VALUES (7, '2025-11-12', '2025-11-14', 2);
INSERT OR IGNORE INTO Reservation VALUES (9, '2026-01-15', '2026-01-18', 4);
INSERT OR IGNORE INTO Reservation VALUES (10, '2026-02-01', '2026-02-05', 2);

-- Évaluations
INSERT OR IGNORE INTO Evaluation VALUES (1, '2025-06-15', 5, 'Excellent séjour, personnel très accueillant.', 1);
INSERT OR IGNORE INTO Evaluation VALUES (2, '2025-07-01', 4, 'Chambre propre, bon rapport qualité/prix.', 2);
INSERT OR IGNORE INTO Evaluation VALUES (3, '2025-08-10', 3, 'Séjour correct mais bruyant la nuit.', 3);
INSERT OR IGNORE INTO Evaluation VALUES (4, '2025-09-05', 5, 'Service impeccable, je recommande.', 4);
INSERT OR IGNORE INTO Evaluation VALUES (5, '2025-09-20', 4, 'Très bon petit-déjeuner, hôtel bien situé.', 5);

-- Réservations-Chambres
INSERT OR IGNORE INTO Reservation_Chambre VALUES (1, 1);
INSERT OR IGNORE INTO Reservation_Chambre VALUES (2, 2);
INSERT OR IGNORE INTO Reservation_Chambre VALUES (3, 3);
INSERT OR IGNORE INTO Reservation_Chambre VALUES (4, 4);
INSERT OR IGNORE INTO Reservation_Chambre VALUES (5, 5);
INSERT OR IGNORE INTO Reservation_Chambre VALUES (7, 6);
INSERT OR IGNORE INTO Reservation_Chambre VALUES (9, 7);
INSERT OR IGNORE INTO Reservation_Chambre VALUES (10, 8);
''')

# Validation des modifications
conn.commit()
conn.close()