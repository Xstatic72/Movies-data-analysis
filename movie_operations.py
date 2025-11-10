"""
Movie Operations Module
Handles CRUD operations and analytical queries on the movies collection
"""

import csv
from bson import ObjectId


# ==================== DATA IMPORT ====================

def import_movies(collection, csv_file_path):
    """
    Import movie data from csv file into MongoDB collection.
    
    Args:
        collection: MongoDB collection object
        csv_file_path: Path to the CSV file containing movie data
        
    Returns:
        int: Number of documents inserted
    """
    try:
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
                    'Director': row['director'].strip(),
                    'Votes': int(row['votes']) if row['votes'].isdigit() else 0
                }
                movies.append(movie)
            
            # Insert all movies into the collection
            if movies:
                result = collection.insert_many(movies)
                count = len(result.inserted_ids)
                print(f"{count} movie records inserted successfully!")
                return count
            else:
                print("No data found in CSV file.")
                return 0
            
    except FileNotFoundError:
        print(f"File not found: {csv_file_path}")
        return 0
    except Exception as e:
        print(f"Error importing movies: {e}")
        return 0


# ==================== CRUD OPERATIONS ====================

def add_movie(collection, movie):
    """
    Create: Add a new movie to the collection.
    
    Args:
        collection: MongoDB collection object
        movie: Dictionary containing movie details
        
    Returns:
        str: Inserted document ID
    """
    try:
        result = collection.insert_one(movie)
        print(f"Movie added with ID: {result.inserted_id}")
        return str(result.inserted_id)
    except Exception as e:
        print(f"Error adding movie: {e}")
        return None


def get_movie_by_title(collection, title):
    """
    Read: Retrieve a movie by its title.
    
    Args:
        collection: MongoDB collection object
        title: Movie title to search for
        
    Returns:
        dict: Movie document if found, None otherwise
    """
    try:
        movie = collection.find_one({"title": title})
        if movie:
            print(f"Found Movie: {movie}")
            return movie
        else:
            print(f"No movie found with title: {title}")
            return None
    except Exception as e:
        print(f"Error retrieving movie: {e}")
        return None


def update_movie_rating(collection, title, new_rating):
    """
    Update: Modify the rating of a movie.
    
    Args:
        collection: MongoDB collection object
        title: Movie title to update
        new_rating: New rating value
        
    Returns:
        int: Number of documents modified
    """
    try:
        result = collection.update_one(
            {"title": title},
            {"$set": {"rating": new_rating}}
        )
        
        if result.modified_count > 0:
            print(f"Updated '{title}' rating to {new_rating}.")
        else:
            print(f"No movie found with title '{title}' or rating already set to {new_rating}.")
            
        return result.modified_count
        
    except Exception as e:
        print(f"Error updating movie: {e}")
        return 0


def delete_movie(collection, title):
    """
    Delete: Remove a movie from the collection.
    
    Args:
        collection: MongoDB collection object
        title: Movie title to delete
        
    Returns:
        int: Number of documents deleted
    """
    try:
        result = collection.delete_one({"title": title})
        
        if result.deleted_count > 0:
            print(f"Deleted movie '{title}'.")
        else:
            print(f"No movie found with title '{title}'.")
            
        return result.deleted_count
        
    except Exception as e:
        print(f"Error deleting movie: {e}")
        return 0


# ==================== AGGREGATION AND ANALYTICAL QUERIES ====================

def year_with_most_movies(collection):
    """
    Find the year with the most movies using aggregation.
    
    Args:
        collection: MongoDB collection object
        
    Returns:
        list: Aggregation result with year and count
    """
    try:
        pipeline = [
            {"$group": {"_id": "$year", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}},
            {"$limit": 1}
        ]
        
        result = list(collection.aggregate(pipeline))
        print(f"Year with Most Movies: {result}")
        return result
        
    except Exception as e:
        print(f"Error in aggregation: {e}")
        return []


def average_votes_per_year(collection, year):
    """
    Calculate the average votes for movies released in a specific year.
    
    Args:
        collection: MongoDB collection object
        year: Year to calculate average votes for
        
    Returns:
        list: Aggregation result with average votes
    """
    try:
        pipeline = [
            {"$match": {"year": year}},
            {"$group": {
                "_id": "$year",
                "avg_votes": {"$avg": "$Votes"}
            }}
        ]
        
        result = list(collection.aggregate(pipeline))
        print(f"Average Votes in {year}: {result}")
        return result
        
    except Exception as e:
        print(f"Error in aggregation: {e}")
        return []


def movies_after_1999(collection):
    """
    Count the number of movies released after 1999.
    
    Args:
        collection: MongoDB collection object
        
    Returns:
        int: Count of movies
    """
    try:
        count = collection.count_documents({"year": {"$gt": 1999}})
        print(f"Movies released after 1999: {count}")
        return count
        
    except Exception as e:
        print(f"Error counting movies: {e}")
        return 0


# ==================== UTILITY FUNCTIONS ====================

def verify_data_import(collection):
    """
    Verify the number of documents in the collection.
    
    Args:
        collection: MongoDB collection object
        
    Returns:
        int: Document count
    """
    try:
        count = collection.count_documents({})
        print(f"Total documents in collection: {count}")
        return count
    except Exception as e:
        print(f"Error verifying data: {e}")
        return 0


if __name__ == "__main__":
    # This allows testing individual functions
    from mongo_connect import get_database
    
    db, collection = get_database()
    if collection:
        # Example: Test CRUD operations
        test_movie = {
            "title": "Test Movie",
            "year": 2023,
            "rating": "PG-13",
            "Director": "Test Director",
            "Votes": 1000
        }
        add_movie(collection, test_movie)
