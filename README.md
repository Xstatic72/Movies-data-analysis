# MongoDB Python Project - Movie Analytics System

## Project Overview
This project implements a comprehensive data management system for movie analytics using Python and MongoDB. It demonstrates real-world data engineering operations including CRUD operations, aggregation pipelines, and data export functionality.

## Project Structure
```
dts314/
│
├── mongo_connect.py         # MongoDB connection handler
├── movie_operations.py      # CRUD and analytical queries
├── export_results.py        # Data export logic to CSV
├── movies.json              # Sample dataset (100 movies)
├── main.py                  # Main execution script
├── README.md                # This file
└── partial_data.csv         # Generated after running main.py
```

## Prerequisites

### 1. Install MongoDB
- **Option A: Local Installation**
  - Download and install [MongoDB Community Edition](https://www.mongodb.com/try/download/community)
  - Start MongoDB service:
    ```bash
    # Windows
    net start MongoDB
    
    # Linux/Mac
    sudo systemctl start mongod
    ```

- **Option B: MongoDB Atlas (Cloud)**
  - Create a free account at [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
  - Create a cluster and get your connection string
  - Update `mongo_connect.py` with your Atlas connection string

### 2. Install Python Dependencies
```bash
pip install pymongo pandas
```

## Dataset
The `movies.json` file contains 100 movie records with the following fields:
- **title**: Movie title
- **year**: Release year
- **rating**: Content rating (G, PG, PG-13, R, Not Rated)
- **Director**: Director name
- **Votes**: Number of votes/ratings

## How to Run

### Running the Complete Project
```bash
python main.py
```

This will execute all tasks in sequence:
1. Connect to MongoDB
2. Import movie data from JSON
3. Perform CRUD operations
4. Execute aggregation queries
5. Export data to CSV

### Running Individual Modules

#### Test MongoDB Connection
```bash
python mongo_connect.py
```

#### Test Movie Operations
```bash
python movie_operations.py
```

#### Test Data Export
```bash
python export_results.py
```

## Features Implemented

### Task 1: MongoDB Connection
- Establishes connection to MongoDB server
- Creates/accesses 'entertainment' database
- Creates/accesses 'movies' collection
- Includes error handling for connection issues

### Task 2: Data Import
- Loads data from `movies.json`
- Inserts all records into MongoDB
- Verifies successful import with document count

### Task 3: CRUD Operations

#### Create
```python
add_movie(collection, {
    "title": "New World",
    "year": 2022,
    "rating": "PG-13",
    "Director": "Ogbu Henry",
    "Votes": 5500
})
```

#### Read
```python
get_movie_by_title(collection, "New World")
```

#### Update
```python
update_movie_rating(collection, "New World", "R")
```

#### Delete
```python
delete_movie(collection, "New World")
```

### Task 4: Aggregation Queries

#### Year with Most Movies
```python
year_with_most_movies(collection)
# Returns: [{'_id': 2006, 'count': X}]
```

#### Average Votes per Year
```python
average_votes_per_year(collection, 2007)
# Returns: [{'_id': 2007, 'avg_votes': X}]
```

#### Movies After 1999
```python
movies_after_1999(collection)
# Returns: Count of movies released after 1999
```

### Task 5: Data Export
Exports selected fields (_id, title, year, rating, Director) to `partial_data.csv`

## Expected Output

When running `main.py`, you should see:
```
============================================================
MOVIE ANALYTICS - MONGODB DATA MANAGEMENT SYSTEM
============================================================

Task 1: Establishing MongoDB Connection...
------------------------------------------------------------
Connected to MongoDB successfully!

Task 2: Importing Movie Data...
------------------------------------------------------------
Cleared existing data from collection.
100 movie records inserted successfully!
Total documents in collection: 100

Task 3: Performing CRUD Operations...
------------------------------------------------------------

(a) CREATE - Adding a new movie:
Movie added with ID: 654f2c8b2d4a9f0...

(b) READ - Retrieving movie by title:
Found Movie: {'title': 'New World', 'year': 2022, 'rating': 'PG-13', ...}

(c) UPDATE - Updating movie rating:
Updated 'New World' rating to R.
Found Movie: {'title': 'New World', 'year': 2022, 'rating': 'R', ...}

Task 4: Executing Aggregation and Analytical Queries...
------------------------------------------------------------

(a) Movies released after 1999:
Movies released after 1999: 99

(b) Year with most movies:
Year with Most Movies: [{'_id': 2012, 'count': 3}]

(c) Average votes for movies in 2007:
Average Votes in 2007: [{'_id': 2007, 'avg_votes': 720000.0}]

Task 5: Exporting Data to CSV...
------------------------------------------------------------
Exported selected fields to partial_data.csv successfully!

Cleaning up: Deleting test movie...
------------------------------------------------------------
Deleted movie 'New World'.

============================================================
ALL TASKS COMPLETED SUCCESSFULLY!
============================================================

Generated Files:
  - partial_data.csv (exported movie data)

Database:
  - Database: entertainment
  - Collection: movies
  - Total Documents: 100
```

## Troubleshooting

### MongoDB Connection Error
**Problem**: `Failed to connect to MongoDB`
**Solution**: 
- Ensure MongoDB service is running
- Check if MongoDB is listening on port 27017
- For Atlas, verify your connection string and network access

### Import Error (pymongo/pandas)
**Problem**: `ModuleNotFoundError: No module named 'pymongo'`
**Solution**:
```bash
pip install pymongo pandas
```

### File Not Found Error
**Problem**: `FileNotFoundError: movies.json`
**Solution**:
- Ensure you're running the script from the correct directory
- Verify `movies.json` exists in the same folder as `main.py`

## Code Quality Features
- ✅ Modular design with separate files for different concerns
- ✅ Comprehensive error handling
- ✅ Detailed docstrings for all functions
- ✅ Type hints and parameter descriptions
- ✅ Clean, readable code following PEP 8 standards
- ✅ Reusable functions that can be imported

## Technologies Used
- **Python 3.8+**: Programming language
- **MongoDB**: NoSQL database
- **PyMongo**: MongoDB driver for Python
- **Pandas**: Data manipulation and CSV export
- **JSON**: Data interchange format
- **BSON**: MongoDB's binary JSON format

## Author
Data Engineering Project - DTS314

## License
Educational Project - Free to use and modify

## Submission Checklist
- ✅ mongo_connect.py - Database connection code
- ✅ movies.json - Dataset with 100 movies
- ✅ movie_operations.py - CRUD and aggregation logic
- ✅ export_results.py - Export functionality
- ✅ main.py - Main execution file
- ✅ README.md - Documentation
- ⏳ partial_data.csv - Generated after running main.py
- ⏳ Screenshot/log - Capture terminal output when running

## Next Steps
1. Install dependencies: `pip install pymongo pandas`
2. Start MongoDB service
3. Run the project: `python main.py`
4. Take a screenshot of the terminal output
5. Verify `partial_data.csv` was created
6. Submit all files as required
