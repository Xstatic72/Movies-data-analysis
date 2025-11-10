"""
Main Execution Script
Orchestrates all MongoDB operations in sequence
"""

from mongo_connect import get_database
from movie_operations import (
    import_movies,
    add_movie,
    get_movie_by_title,
    update_movie_rating,
    delete_movie,
    year_with_most_movies,
    average_votes_per_year,
    movies_after_1999,
    verify_data_import
)
from export_results import export_partial_data


def main():
    """
    Main function to execute all project tasks in sequence.
    """
    print("=" * 60)
    print("MOVIE ANALYTICS - MONGODB DATA MANAGEMENT SYSTEM")
    print("=" * 60)
    print()
    
    # ==================== Task 1: Connect to MongoDB ====================
    print("Task 1: Establishing MongoDB Connection...")
    print("-" * 60)
    db, collection = get_database()
    
    if collection is None:
        print("Failed to connect to MongoDB. Exiting...")
        return
    
    print()
    
    # ==================== Task 2: Import Data ====================
    print("Task 2: Importing Movie Data...")
    print("-" * 60)
    
    # Clear existing data for clean run (optional)
    collection.delete_many({})
    print("Cleared existing data from collection.")
    
    # Import movies from JSON file
    import_movies(collection, 'movies.csv')
    
    # Verify import
    verify_data_import(collection)
    print()
    
    # ==================== Task 3: CRUD Operations ====================
    print("Task 3: Performing CRUD Operations...")
    print("-" * 60)
    
    # (a) Create: Add a new movie
    print("\n(a) CREATE - Adding a new movie:")
    new_movie = {
        "title": "New World",
        "year": 2022,
        "rating": "PG-13",
        "Director": "Ogbu Henry",
        "Votes": 5500
    }
    add_movie(collection, new_movie)
    
    # (b) Read: Retrieve movie by title
    print("\n(b) READ - Retrieving movie by title:")
    get_movie_by_title(collection, "New World")
    
    # (c) Update: Modify movie rating
    print("\n(c) UPDATE - Updating movie rating:")
    update_movie_rating(collection, "New World", "R")
    
    # Verify the update
    get_movie_by_title(collection, "New World")
    
    print()
    
    # ==================== Task 4: Aggregation & Analytics ====================
    print("Task 4: Executing Aggregation and Analytical Queries...")
    print("-" * 60)
    
    # (a) Count movies after 1999
    print("\n(a) Movies released after 1999:")
    movies_after_1999(collection)
    
    # (b) Find year with most movies
    print("\n(b) Year with most movies:")
    year_with_most_movies(collection)
    
    # (c) Average votes for movies in a specific year
    print("\n(c) Average votes for movies in 2007:")
    average_votes_per_year(collection, 2007)
    
    print()
    
    # ==================== Task 5: Export Data ====================
    print("Task 5: Exporting Data to CSV...")
    print("-" * 60)
    export_partial_data(collection, 'partial_data.csv')
    print()
    
    # ==================== Clean up: Delete test movie ====================
    print("Cleaning up: Deleting test movie...")
    print("-" * 60)
    delete_movie(collection, "New World")
    print()
    
    # ==================== Summary ====================
    print("=" * 60)
    print("ALL TASKS COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    print("\nGenerated Files:")
    print("  - partial_data.csv (exported movie data)")
    print("\nDatabase:")
    print(f"  - Database: {db.name}")
    print(f"  - Collection: {collection.name}")
    print(f"  - Total Documents: {collection.count_documents({})}")
    print()


if __name__ == "__main__":
    main()
