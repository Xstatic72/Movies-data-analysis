"""
MongoDB Connection Module
Handles connection to MongoDB database and collection
"""
import csv
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError


def get_database():
    """
    Establishes connection to MongoDB and returns the database object.
    
    Returns:
        database: MongoDB database object for 'entertainment' database
        collection: MongoDB collection object for 'movies' collection
    """
    try:
        # Create a connection to MongoDB (local instance)
        # Change the connection string if using MongoDB Atlas
        client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=5000)
        
        # Test the connection
        client.admin.command('ping')
        
        # Access the database
        database = client['entertainment']
        
        # Access the collection
        collection = database['movies']
        
        print("Connected to MongoDB successfully!")
        
        return database, collection
        
    except ConnectionFailure:
        print("Failed to connect to MongoDB. Please ensure MongoDB is running.")
        return None, None
    except ServerSelectionTimeoutError:
        print("MongoDB server not available. Please start MongoDB service.")
        return None, None
    except Exception as e:
        print(f"An error occurred while connecting to MongoDB: {e}")
        return None, None
    
def import_csv_to_mongodb(csv_file_path):
    """
    Imports CSV data into MongoDB collection.
    
    Args:
        csv_file_path: Path to the CSV file
    """
    # Get database and collection
    database, collection = get_database()
    
    if database is None or collection is None:
        print("Failed to connect to database. Aborting import.")
        return
    
    try:
        # Clear existing data (optional - comment out if you want to keep existing data)
        print("Clearing existing data from collection...")
        collection.delete_many({})
        
        # Read CSV file
        with open(csv_file_path, 'r', encoding='utf-8') as csv_file:
            csv_reader = csv.DictReader(csv_file)
            
            # Convert CSV rows to list of dictionaries
            movies = []
            for row in csv_reader:
                # Convert year and votes to integers
                movie = {
                    'title': row['title'].strip(),
                    'year': int(row['year']) if row['year'].isdigit() else 0,
                    'rating': row['rating'].strip(),
                    'director': row['director'].strip(),
                    'votes': int(row['votes']) if row['votes'].isdigit() else 0
                }
                movies.append(movie)
            
            # Insert all movies into MongoDB
            if movies:
                result = collection.insert_many(movies)
                print(f"Successfully imported {len(result.inserted_ids)} movies into MongoDB!")
                print(f"Database: entertainment")
                print(f"Collection: movies")
            else:
                print("No data found in CSV file.")
                
    except FileNotFoundError:
        print(f"Error: CSV file not found at {csv_file_path}")
    except Exception as e:
        print(f"An error occurred during import: {e}")


def close_connection(client):
    """
    Closes the MongoDB connection.
    
    Args:
        client: MongoClient instance to close
    """
    if client:
        client.close()
        print("MongoDB connection closed.")


if __name__ == "__main__":
    # Test the connection
    # db, collection = get_database()
    # if db and collection is not None:
    #     print(f"Database: {db.name}")
    #     print(f"Collection: {collection.name}")


    csv_path = r"C:\Users\xstat\OneDrive\Documents\dts314\Movies analytics\movies.csv"
    
    print("Starting CSV import to MongoDB...")
    print(f"CSV file: {csv_path}")
    print("-" * 50)
    
    import_csv_to_mongodb(csv_path)
    
    print("-" * 50)
    print("Import process completed!")