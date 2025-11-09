"""
Export Results Module
Handles exporting MongoDB data to CSV format
"""

import csv
import pandas as pd


def export_partial_data(collection, output_file='partial_data.csv'):
    """
    Export selected fields from the movies collection to a CSV file.
    
    Fields exported: _id, title, year, rating, Director
    
    Args:
        collection: MongoDB collection object
        output_file: Name of the output CSV file (default: partial_data.csv)
        
    Returns:
        bool: True if export successful, False otherwise
    """
    try:
        # Query all documents and project only the required fields
        movies = collection.find(
            {},
            {"_id": 1, "title": 1, "year": 1, "rating": 1, "Director": 1}
        )
        
        # Convert cursor to list
        movies_list = list(movies)
        
        if not movies_list:
            print("No data found in the collection to export.")
            return False
        
        # Convert to DataFrame for easier CSV export
        df = pd.DataFrame(movies_list)
        
        # Save to CSV
        df.to_csv(output_file, index=False)
        
        print(f"Exported selected fields to {output_file} successfully!")
        return True
        
    except Exception as e:
        print(f"Error exporting data: {e}")
        return False


def export_all_data(collection, output_file='all_movies.csv'):
    """
    Export all fields from the movies collection to a CSV file.
    
    Args:
        collection: MongoDB collection object
        output_file: Name of the output CSV file (default: all_movies.csv)
        
    Returns:
        bool: True if export successful, False otherwise
    """
    try:
        # Query all documents
        movies = collection.find({})
        
        # Convert cursor to list
        movies_list = list(movies)
        
        if not movies_list:
            print("No data found in the collection to export.")
            return False
        
        # Convert to DataFrame
        df = pd.DataFrame(movies_list)
        
        # Convert ObjectId to string for CSV compatibility
        if '_id' in df.columns:
            df['_id'] = df['_id'].astype(str)
        
        # Save to CSV
        df.to_csv(output_file, index=False)
        
        print(f"Exported all data to {output_file} successfully!")
        return True
        
    except Exception as e:
        print(f"Error exporting data: {e}")
        return False


def export_custom_query(collection, query, output_file='custom_export.csv'):
    """
    Export results of a custom query to CSV.
    
    Args:
        collection: MongoDB collection object
        query: MongoDB query dictionary
        output_file: Name of the output CSV file
        
    Returns:
        bool: True if export successful, False otherwise
    """
    try:
        # Execute the query
        movies = collection.find(query)
        
        # Convert cursor to list
        movies_list = list(movies)
        
        if not movies_list:
            print("No data found matching the query.")
            return False
        
        # Convert to DataFrame
        df = pd.DataFrame(movies_list)
        
        # Convert ObjectId to string for CSV compatibility
        if '_id' in df.columns:
            df['_id'] = df['_id'].astype(str)
        
        # Save to CSV
        df.to_csv(output_file, index=False)
        
        print(f"Exported query results to {output_file} successfully!")
        return True
        
    except Exception as e:
        print(f"Error exporting data: {e}")
        return False


if __name__ == "__main__":
    # This allows testing the export function
    from mongo_connect import get_database
    
    db, collection = get_database()
    if collection:
        export_partial_data(collection)
