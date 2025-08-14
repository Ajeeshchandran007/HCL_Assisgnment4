import pandas as pd

def load_movies(file_path):
    """Load movies from CSV file."""
    return pd.read_csv(file_path)

def get_top_movies_by_genre(movies_df, genre, n=5):
    """Get top N movies for a specific genre."""
    # Filter movies by genre
    genre_movies = movies_df[movies_df['genre'] == genre]
    
    # Sort by rating in descending order
    top_movies = genre_movies.sort_values('rating', ascending=False)
    
    # Return top N movies (or all if less than N are available)
    return top_movies.head(n)

def main():
    # Load movies data
    movies_df = load_movies('movies.csv')
    
    # Get unique genres for user reference
    genres = movies_df['genre'].unique()
    
    # Print available genres
    print("\nAvailable genres:")
    print(", ".join(genres))
    
    # Get user input
    genre = input("\nEnter a genre to get recommendations: ").strip()
    
    # Check if genre exists
    if genre not in genres:
        print(f"\nError: Genre '{genre}' not found. Please choose from available genres.")
        return
    
    # Get top 5 movies for the selected genre
    top_movies = get_top_movies_by_genre(movies_df, genre)
    
    # Display results
    print(f"\nTop {len(top_movies)} movies in {genre} genre:")
    for idx, (_, movie) in enumerate(top_movies.iterrows(), 1):
        print(f"{idx}. {movie['title']} (Rating: {movie['rating']})")

if __name__ == "__main__":
    main()
