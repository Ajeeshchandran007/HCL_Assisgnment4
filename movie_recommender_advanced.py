import pandas as pd
import numpy as np
from pathlib import Path
import sys
from typing import Optional, List, Dict

class MovieRecommender:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.movies_df: Optional[pd.DataFrame] = None
        self.genre_stats: Dict[str, Dict] = {}

    def load_movies(self) -> None:
        """Load and validate movies from CSV file."""
        try:
            if not Path(self.file_path).exists():
                raise FileNotFoundError(f"Movie database file '{self.file_path}' not found!")
            
            # Read CSV with proper error handling
            self.movies_df = pd.read_csv(self.file_path)
            
            # Validate required columns
            required_columns = {'title', 'genre', 'rating'}
            missing_columns = required_columns - set(self.movies_df.columns)
            if missing_columns:
                raise ValueError(f"Missing required columns: {', '.join(missing_columns)}")
            
            # Clean data
            self.movies_df['genre'] = self.movies_df['genre'].str.strip()
            
            # Convert ratings to numeric, replacing invalid values with NaN
            self.movies_df['rating'] = pd.to_numeric(self.movies_df['rating'], errors='coerce')
            
            # Drop rows with invalid ratings
            invalid_ratings = self.movies_df['rating'].isna()
            if invalid_ratings.any():
                print(f"Warning: Dropped {invalid_ratings.sum()} rows with invalid ratings")
                self.movies_df = self.movies_df.dropna(subset=['rating'])
            
            # Calculate genre statistics
            self._calculate_genre_stats()
            
        except Exception as e:
            raise ValueError(f"Error loading movie database: {str(e)}")

    def _calculate_genre_stats(self) -> None:
        """Calculate statistics for each genre."""
        for genre in self.get_available_genres():
            genre_movies = self.movies_df[self.movies_df['genre'] == genre]
            self.genre_stats[genre] = {
                'count': len(genre_movies),
                'avg_rating': genre_movies['rating'].mean(),
                'min_rating': genre_movies['rating'].min(),
                'max_rating': genre_movies['rating'].max()
            }

    def get_available_genres(self) -> List[str]:
        """Get sorted list of unique genres."""
        if self.movies_df is None:
            return []
        return sorted(self.movies_df['genre'].unique())

    def get_genre_stats(self, genre: str) -> Optional[Dict]:
        """Get statistics for a specific genre."""
        return self.genre_stats.get(genre)

    def get_top_movies_by_genre(self, genre: str, n: int = 5) -> pd.DataFrame:
        """Get top N movies for a specific genre."""
        if self.movies_df is None:
            return pd.DataFrame()

        # Case-insensitive genre matching
        genre_movies = self.movies_df[self.movies_df['genre'].str.lower() == genre.lower()]
        
        if genre_movies.empty:
            return pd.DataFrame()
        
        return genre_movies.sort_values(['rating', 'title'], 
                                      ascending=[False, True]).head(n)

    def get_movies_above_rating(self, min_rating: float) -> pd.DataFrame:
        """Get all movies above specified rating."""
        if self.movies_df is None:
            return pd.DataFrame()
        
        return self.movies_df[self.movies_df['rating'] >= min_rating].sort_values(
            'rating', ascending=False)

def print_separator(char: str = '=', length: int = 50) -> None:
    """Print a separator line."""
    print(f"\n{char * length}\n")

def display_genre_stats(stats: Dict) -> None:
    """Display statistics for a genre."""
    print(f"Genre Statistics:")
    print(f"Number of movies: {stats['count']}")
    print(f"Average rating: {stats['avg_rating']:.2f}")
    print(f"Rating range: {stats['min_rating']:.1f} - {stats['max_rating']:.1f}")

def main():
    try:
        recommender = MovieRecommender('movies.csv')
        print("Loading movie database...")
        recommender.load_movies()
        
        while True:
            print_separator()
            print("Movie Recommender Menu:")
            print("1. Get recommendations by genre")
            print("2. Show all movies above rating")
            print("3. Show genre statistics")
            print("4. Quit")
            
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '4':
                print("\nThank you for using Movie Recommender!")
                break
            
            if choice == '1':
                # Genre-based recommendations
                print_separator()
                genres = recommender.get_available_genres()
                print("Available genres:")
                print(", ".join(genres))
                
                genre = input("\nEnter a genre: ").strip()
                if genre.lower() not in [g.lower() for g in genres]:
                    print(f"\nError: '{genre}' is not a valid genre!")
                    continue
                
                stats = recommender.get_genre_stats(genre)
                if stats:
                    print_separator('-', 30)
                    display_genre_stats(stats)
                
                top_movies = recommender.get_top_movies_by_genre(genre)
                print_separator('-', 30)
                print(f"Top {len(top_movies)} movies in {genre} genre:")
                
                if top_movies.empty:
                    print(f"No movies found in the {genre} genre.")
                else:
                    for idx, (_, movie) in enumerate(top_movies.iterrows(), 1):
                        print(f"{idx}. {movie['title']:<40} Rating: {movie['rating']:.1f}")
            
            elif choice == '2':
                # Movies above rating
                try:
                    min_rating = float(input("\nEnter minimum rating (0-10): ").strip())
                    if not 0 <= min_rating <= 10:
                        print("Rating must be between 0 and 10!")
                        continue
                    
                    movies = recommender.get_movies_above_rating(min_rating)
                    print_separator()
                    print(f"Movies with rating >= {min_rating}:")
                    
                    if movies.empty:
                        print(f"No movies found with rating >= {min_rating}")
                    else:
                        for idx, (_, movie) in enumerate(movies.iterrows(), 1):
                            print(f"{idx}. {movie['title']:<40} ({movie['genre']:<10}) Rating: {movie['rating']:.1f}")
                
                except ValueError:
                    print("Please enter a valid number!")
            
            elif choice == '3':
                # Show genre statistics
                print_separator()
                print("Genre Statistics Summary:")
                for genre in recommender.get_available_genres():
                    stats = recommender.get_genre_stats(genre)
                    print_separator('-', 30)
                    print(f"\n{genre}:")
                    display_genre_stats(stats)
            
            else:
                print("\nInvalid choice! Please enter a number between 1 and 4.")
                
    except Exception as e:
        print(f"\nError: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
