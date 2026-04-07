import random
watchlist = []
def add_movie( watchlist, title, genre, rating, suggested_by):
    movie ={
        "title": title,
        "genre": genre,
        "rating": rating,
        "suggested_by": suggested_by,   
        "watched": False
    }
    watchlist.append(movie)
print("Movie added!")

def show_watchlist(watchlist):
    if len(watchlist) == 0:
        print("Your watchlist is empty.")
    else:
        for i, movie in enumerate(watchlist, 1):
            status = "Watched" if movie["watched"] else "Not Watched"
            print(f"{i}. {movie['title']} ({movie['genre']}) - Rating: {movie['rating']} - Suggested by: {movie['suggested_by']} - Status: {status}")

def pick_movie(watchlist):
    if len(watchlist) == 0:
        print("Your watchlist is empty.")
    else:
        unwatched = [] 
        for movie in watchlist:
            if not movie ["watched"]:
                unwatched.append(movie)
        if unwatched:
            movie = random.choice(unwatched)
            print(f"Tonight watch: {movie['title']} ({movie['genre']}) - Suggested by: {movie['suggested_by']}")
        else:
            print("All movies in your watchlist have been watched.")
           
def mark_as_watched(watchlist, title):
    for movie in watchlist:
        if movie["title"].lower() == title.lower():
            movie["watched"] = True
            print(f"Marked '{movie['title']}' as watched.")
            return
    print(f"Movie '{title}' not found in your watchlist.")

def run_app():
    while True:
        print("\n1. Add movie")
        print("2. Show watchlist")
        print("3. Pick a movie")
        print("4. Mark as watched")
        print("5. Quit")
        choice = input("Choose an option: ")
        if choice == "1":
            title = input("Movie Title: ")
            genre = input("Genre: ")
            rating = input("Rating (1-10): ")
            suggested_by = input("Suggested by: ")
            add_movie(watchlist, title, genre, rating, suggested_by)
        elif choice == "2":
            show_watchlist(watchlist)
        elif choice == "3":
            pick_movie(watchlist)
        elif choice == "4":
            title = input("Enter the title of the movie you watched: ")
            mark_as_watched(watchlist, title)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")  
if __name__ == "__main__":
    run_app()
