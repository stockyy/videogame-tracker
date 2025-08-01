import textwrap
from datetime import datetime # For cahning release date from unix time to human readable format
# Class to hold attributes of a game
# Used for printing, reading from API, reading & writing to 

class Game:
    # Initialises variables used for printing in case they don't get a value assigned to them
    def __init__(self):
        self.lists = []
        self.first_release_date = "N/A"
        self.PEGI_age_rating = "N/A"
        self.total_rating = "N/A"
        self.total_rating_count = None
        self.summary = "N/A"
        self.storyline = "N/A"
        self.genre_names = "N/A"
        self.gamemode_names = "N/A"
        self.theme_names = "N/A"
        self.gametype_name = "N/A"
        self.platform_names = "N/A"
        self.similar_game_names = "N/A"
    
    # Gets game data from game_dict and assigns each bit of data to a respective variable
    # Has try excepts around most data points in case a data point isnt on the igdb database for the inputted game
    def add_api_data(self, game_dict):
        #game_dict is a list with 1 dictionary in it
        for dictionary in game_dict:
            # Save PEGI Age rating
            try:
                for dict in dictionary["age_ratings"]:
                    if dict["rating_category"]["organization"]["name"] == "PEGI":
                        self.PEGI_age_rating = [str(rating_org["rating_category"]["rating"]) for rating_org in dictionary["age_ratings"] if rating_org["rating_category"]["organization"]["name"] == "PEGI"]
            except KeyError:
                pass
            # Save name, rating, rating count, storyline, summary 
            self.name = dictionary["name"]
            try:
                self.total_rating = dictionary["total_rating"]
                self.total_rating_count = dictionary["total_rating_count"]
            except KeyError:
                pass
            try:
                self.storyline = dictionary["storyline"]
            except KeyError:
                pass
            try:
                self.summary = dictionary["summary"]
            except KeyError:
                pass
            # Save genre names and ids
            try:
                self.genre_ids = [genre["id"] for genre in dictionary["genres"]]
                self.genre_names = [genre["name"] for genre in dictionary["genres"]]
            except KeyError:
                pass
            # Save game mode names and ids
            try:
                self.gamemode_ids = [gamemode["id"] for gamemode in dictionary["game_modes"]]
                self.gamemode_names = [gamemode["name"] for gamemode in dictionary["game_modes"]]
            except KeyError:
                pass
            # Save game type name and id
            try:
                self.gametype_id = dictionary["game_type"]["id"]
                self.gametype_name = dictionary["game_type"]["type"]
            except KeyError:
                pass
            # Save platform names and ids
            try:
                self.platform_ids = [platform["id"] for platform in dictionary["platforms"]]
                self.platform_names = [platform["name"] for platform in dictionary["platforms"]]
            except KeyError:
                pass
            # Save theme names and ids
            try:
                self.theme_ids = [theme["id"] for theme in dictionary["themes"]]
                self.theme_names = [theme["name"] for theme in dictionary["themes"]]
            except KeyError:
                pass
            # Save similar game names and ids
            try:
                self.similar_game_ids = [similar_game["id"] for similar_game in dictionary["similar_games"]]
                self.similar_game_names = [similar_game["name"] for similar_game in dictionary["similar_games"]]
            except KeyError:
                pass
            # Release date
            timestamp = dictionary["first_release_date"]
            self.first_release_date = datetime.utcfromtimestamp(timestamp).strftime('%d %B, %Y')
    
    # Performs a series of sql queries to add data to attrbutes from the local database
    def add_local_data(self):
        pass
    
    # Prints all attributes, used for some testing, not a robust function
    def print_all_attributes(self):
        print(f"Name: {self.name}")
        print(f"Age Rating (PEGI): {int(self.PEGI_age_rating[-1])}")
        print(f"Storyline: {self.storyline}")
        print(f"Total_rating: {self.total_rating}")
        print(f"Total rating count: {self.total_rating_count}")
        print(f"Summary: {self.summary}")
        print(f"Genres: {', '.join(self.genre_names)}")
        print(f"Genre ids: {self.genre_ids}")
        print(f"Gamemodes:{', '.join(self.gamemode_names)}")
        print(f"Gamemode ids: {self.gamemode_ids}")
        print(f"Game type id:{self.gametype_id}")
        print(f"Game type: {self.gametype_name}")
        print(f"Platforms: {', '.join(self.platform_names)}")
        print(f"Platform ids: {self.platform_ids}")
        print(f"Game Themes: {', '.join(self.theme_names)}")
        print(f"Game Theme ids: {self.theme_ids}")
        print(f"Similar games: {', '.join(self.similar_game_names)}")
        print(f"Similar game ids: {self.similar_game_ids}")
        print(f"Release date: {self.first_release_date}")

    # Prints the detailed information for the game in a nice format
    def pretty_print_details(self):
        print("\n" + "="*60)
        game_name_line = f"           {self.name.upper()}           "
        # Center the game name within the available width, or ensure it fits
        name_padding = (60 - len(self.name)) // 2
        if name_padding < 0: name_padding = 0 # handle very long names
        print(" " * name_padding + self.name.upper())

        print("="*60)

        print(f"\nRelease Date: {self.first_release_date if self.first_release_date else 'N/A'}")
        
        pegi_display = "N/A"
        if self.PEGI_age_rating: # Check if list is not empty
            try:
                # Attempt to use the last rating as per your original print method logic
                pegi_display = str(int(self.PEGI_age_rating[-1]))
            except (ValueError, IndexError, TypeError):
                pass
        print(f"PEGI Age Rating: {pegi_display}")

        print("\n--- Ratings ---")
        rating_display = f"{self.total_rating:.1f}/100" if isinstance(self.total_rating, (int, float)) else "N/A"
        rating_count_display = f"(from {self.total_rating_count} ratings)" if isinstance(self.total_rating_count, int) else ""
        print(f"Overall Rating: {rating_display} {rating_count_display}")

        print("\n--- Description ---")
        if self.summary:
            print("Summary:")
            print(textwrap.fill(self.summary, width=60, initial_indent="  ", subsequent_indent="  "))
        else:
            print("Summary: N/A")

        if self.storyline:
            print("\nStoryline:")
            print(textwrap.fill(self.storyline, width=60, initial_indent="  ", subsequent_indent="  "))
        else:
            print("\nStoryline: N/A")

        print("\n--- Gameplay & Categorization ---")
        print(f"Genres: {', '.join(self.genre_names) if self.genre_names else 'N/A'}")
        print(f"Game Modes: {', '.join(self.gamemode_names) if self.gamemode_names else 'N/A'}")
        print(f"Themes: {', '.join(self.theme_names) if self.theme_names else 'N/A'}")
        # Only print game type if it is not the main game
        if self.gametype_name != "Main Game": 
            print(f"Game Type: {self.gametype_name if self.gametype_name else 'N/A'}")

        print("\n--- Platforms ---")
        print(f"Available on: {', '.join(self.platform_names) if self.platform_names else 'N/A'}")

        if self.similar_game_names:
            print("\n--- Similar Games ---")
            print(", ".join(self.similar_game_names))
        else:
            print("\n--- Similar Games ---\nN/A")
        
        print("\n--- Your Lists ---")
        if len(self.lists) > 1:
            formatted_list_names = ", ".join([f'"{list_name}" ' for list_name in self.lists[:-1]]) + f'and "{self.lists[-1]}"'
            print(f'This game is on your {formatted_list_names} lists')
        elif len(self.lists) == 1:
            print(f'This game is on your "{self.lists[0]}" list')
        else:
            print("This game is not on any of your lists")    
        
        print("\n" + "="*60 + "\n")

    def write_to_database(self):
        pass

    def update_database_entry(self):
        pass