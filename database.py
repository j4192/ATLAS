
import sqlite3

def connect():
    return sqlite3.connect("atlas.db")


def create_tables():
    connection = connect()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS people (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            location TEXT,
            source TEXT,
            verification TEXT DEFAULT 'Unverified'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS organisations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            location TEXT,
            source TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS relationships (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            person_id INTEGER NOT NULL,
            organisation_id INTEGER NOT NULL,
            relationship TEXT NOT NULL,
            source TEXT NOT NULL,
            verification TEXT DEFAULT 'Unverified',
            FOREIGN KEY (person_id) REFERENCES people(id),
            FOREIGN KEY (organisation_id) REFERENCES organisations(id)
        )
    """)

    connection.commit()
    connection.close()


def add_person(name, description, location, source):
    connection = connect()
    connection.execute("""
        INSERT INTO people (name, description, location, source)
        VALUES (?, ?, ?, ?)
    """, (name, description, location, source))
    connection.commit()
    connection.close()


def get_people():
    connection = connect()
    people = connection.execute("SELECT * FROM people").fetchall()
    connection.close()
    return people


def add_organisation(name, description, location, source):
    connection = connect()
    connection.execute("""
        INSERT INTO organisations (name, description, location, source)
        VALUES (?, ?, ?, ?)
    """, (name, description, location, source))
    connection.commit()
    connection.close()


def get_organisations():
    connection = connect()
    organisations = connection.execute(
        "SELECT * FROM organisations"
    ).fetchall()
    connection.close()
    return organisations


def add_relationship(person_id, organisation_id, relationship, source):
    connection = connect()
    connection.execute("""
        INSERT INTO relationships
        (person_id, organisation_id, relationship, source)
        VALUES (?, ?, ?, ?)
    """, (person_id, organisation_id, relationship, source))
    connection.commit()
    connection.close()


def get_relationships():
    connection = connect()
    relationships = connection.execute("""
        SELECT
            relationships.id,
            people.name,
            organisations.name,
            relationships.relationship,
            relationships.source,
            relationships.verification
        FROM relationships
        JOIN people ON relationships.person_id = people.id
        JOIN organisations
            ON relationships.organisation_id = organisations.id
    """).fetchall()
    connection.close()
    return relationships


create_tables()

