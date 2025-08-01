'''
This File contains functions that are used for searching the IGDB API for games
These functions contain 
'''

from igdb_api_functions import *

# number of games to show on each page of a search
entries_per_page = 5

# Contains the main logic for searching the IGDB database 
# Returns list of games matching search term
# Each game entry in list only contains basic info about the game
def game_search(input):
    print("Searching...")
    # url for API endpoint
    url = 'https://api.igdb.com/v4/games' 
    # filters
    filter_dict = get_filters()
    sort_value, sort_order, filter_string = return_filter_string(filter_dict)
    # apocalypso query:
    query_body = f"""
    search "{input}";
    fields name, release_dates.y, total_rating, total_rating_count, platforms.name, genres.name, game_type.type, dlcs.name, parent_game.name;
    where {filter_string}total_rating_count >= 5;
    limit 100;
    """
    # Make request
    games = make_api_request(url, query_body)
    # If search failed, exit function
    if games == None:
        print("Search failed")
        return None
    return games

# Take in unsorted list and return sorted list
def bubblesort_by_int(input_list, sort_key, descending):
    # make copy of list
    new_list = input_list.copy()
    # variable for asc/desc:
    desc = False
    if descending == "desc":
        desc = True
    # Variable for bubble sort
    swapped = False
    while True:
        swapped = False
        # If desc, move smallest to end of the list
        if desc:
            for i in range(1, len(new_list)):
                if int(new_list[i-1][sort_key]) < int(new_list[i][sort_key]):
                    temp = new_list[i]
                    new_list[i] = new_list[i-1]
                    new_list[i-1] = temp
                    swapped = True
        # If not desc, moce the largest to the end of the list
        else:
            for i in range(1, len(new_list)):
                if int(new_list[i-1][sort_key]) > int(new_list[i][sort_key]):
                    temp = new_list[i]
                    new_list[i] = new_list[i-1]
                    new_list[i-1] = temp
                    swapped = True
        # If no swaps occur, sort finished
        if swapped == False:
            break      
    return new_list

# Prints a page of the search results
# Prints number of search results & and current/maximum page numbers
# Prints basic information for each game
def print_search_results(results, page, max_pages, number_of_results):
    # Counter for 
    counter = 1
    print(f"Search Results ({number_of_results} results): ")
    print(f"---Page {page}/{max_pages}---")
    for game in results:
        # get name, genres, release_date, platforms variables (try except in case empty fields)
        name = game['name']
        try:
            genres = [genre['name'] for genre in game['genres']]
        except KeyError:
            genres = ""
        release_date = min([year['y'] for year in game['release_dates'] if "y" in year.keys()])
        platforms = [platform['name'] for platform in game['platforms']]
        # Only say game type if not main game
        game_type = game['game_type']['type']
        if game_type == "Main Game":
            game_type = None
        # Round rating or make N/A if doesn't exist
        rating = round(float(game["total_rating"]), 1)
        total_rating_count = game["total_rating_count"]
        # Print game details:
        print(f"{counter}. {name} ({release_date})")
        print(f"    Genre(s): {', '.join(genres) if genres != '' else 'N/A'}")
        print(f"    Platform(s): {', '.join(platforms)}")
        if game_type:
            print(f"    Game Type: {game_type}")
        print(f"    Rating: {rating} ({total_rating_count} reviews)")
        counter += 1

# Asks user for input when displaying search results
# Takes in search results to be able to access game names and ids
# Returns user input, (next/previous page, quit, game selection)
# If user selected a game, returns a tuple (game_name, release_year, game_id)
def input_for_search(games, current_page, max_pages):
    # Loops until valid input is received
    while True:
        # Get user input
        choice = input(f"Enter 1-{entries_per_page} for more options on a game, 'A'/'D' for previous/next page, or 'C' to go back: ")
        # try to turn into int so it is correct type for future use
        try:
            choice = int(choice)
        # if char then make it a capital
        except ValueError:
            choice = choice.upper()
        # If option wasn't a valid entry, tell the user
        if (choice not in range(1, entries_per_page+1)) and (choice != 'D' ) and (choice != 'A') and (choice != 'C'):
            print("Invalid input!")
        elif choice == 'D' and current_page==max_pages:
            print("No more pages!")
        elif choice == 'A' and current_page==1:
            print("You are already on the first page!")
        else:
            break

    # If user selected an game (an int), then return tuple with game name and id 
    if type(choice) == int:
        index = ((current_page-1)*5)+(choice-1)
        game_info = games[index] # getting game info from original list of games passed into function
        return (game_info['name'], min([year['y'] for year in game_info['release_dates'] if "y" in year.keys()]), game_info['id'])
    # if char (A or D) then return it to switch pages
    else:
        return choice

""" Removed function: # Displays a menu & hundles user input for the options for a game
# Takes argument game_tuple, containing (game_name, release_year, game_id)
# Returns 1 for see
#  more info, 2 for adding game to list
def game_options_menu(game_tuple):
    while True:
        # Print game name and release date
        print(f"{game_tuple[0]}, ({game_tuple[1]})")
        # Print options
        print("    1. See more information")
        print("    2. Add to one of your lists")
        print("    3. Go back")
        # get user action (try except in case entry is a char/string)
        user_input = input("Enter your choice (1-3): ")
        try:
            user_input = int(user_input)
        except:
            pass
        if user_input == 1:
            return 1
        elif user_input == 2:
            return 2
        elif user_input == 3:
            break   # Exit function
        else:
            print("Invalid input! Please enter an integer from 1-3") """

# Returns game data for a singular game
# Returns none if there was an error in calling the API
def get_game_data(game_id):
    url = "https://api.igdb.com/v4/games"
    query = f"""
    f name, age_ratings.rating_category.organization.name, age_ratings.rating_category.rating, storyline, total_rating, total_rating_count, summary, genres.name,
    game_modes.name, game_type.type, platforms.name, themes.name, similar_games.name, dlcs.name, parent_game.name, release_dates.y, first_release_date;
    where id = {game_id};
""" 
    game_data = make_api_request(url, query) 
    return game_data # Will be none if API request had an error

# Prints a menu of possible lists to add a game to and asks user which one
# Asks the user if they are sure about their choice
# Returns 1-4 for respective lists or None to go back
def add_to_list_menu(game_tuple):
    list_options = {1:"Playing", 2:"Backlog", 3:"Completed", 4:"Dropped"}
    print("1: Playing")
    print("2: Backlog")
    print("3: Completed")
    print("4: Dropped")
    while True:
        choice = input(f'What list would you like to add "{game_tuple[0]}" to? (Enter \'C\' to go back) ')
        try:
            choice = int(choice)
            # If in correct range, return choice
            if choice in [1, 2, 3, 4]:
                # Confirm choice
                while True:
                    sure = input(f'Are you sure you would like to add "{game_tuple[0]}" to your "{list_options[choice]}" list? (Y/N) ')
                    if sure.upper() == "Y":
                        return int(choice)
                    elif sure.upper() == "N":
                        break
                    else:
                        print("Please only enter 'Y' or 'N'")
            else:
                print("Please only enter an integer from 1-4, or 'C' to go back")
        # If int conversion fails
        except:
            # Return None to quit
            if choice.upper() == "C":
                return None
            else: 
                print("Please only enter an integer from 1-4, or 'C' to go back")

def get_filters():
    with open("search/search_filters.json", "r") as f:
        filters = json.load(f)
    return filters

def return_filter_string(filter_dict):
    filter_string = f""
    for key in filter_dict.keys():
        if key == "sort":
            sort_value = filter_dict["sort"]
        elif key == "order":
            sort_order = filter_dict["order"]
        else:
            for value in filter_dict[key]:
                filter_string += f"{key}.id = {value} & "
    return sort_value, sort_order, filter_string

def view_filters(filter_dict):
    for key in filter_dict.keys():
        print(f"    {key}: {filter_dict[key]}")

def change_filters():
    filter_dict = get_filters()
    print("Current Filters:")
    view_filters(filter_dict)
    choice = input("Would you like to change platforms (1), sort key (2), sort order(3) or clear filters(4)? ")
    match choice:
        case 1:
            print("Can't do that yet matey")
        case 2:
            print("Sort by options:")
            print("    1. Total rating")
            print("    2. Number of ratings")
        case 3:
            print

def handle_filter_input(num_options):
    pass
