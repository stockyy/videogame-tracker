from game_api_search import *
from game import *

def add_to_list(game_id):
    pass

# Contains loop for search results
# Displays search results on pages
# User can choose to view more information, or add game to a list 
def results_loop(games):
    # sort games by criteria in settings
    games = bubblesort_by_int(games, "total_rating", "desc")

    # Find number of results
    number_of_results = len(games)
    # Return none if 0 results:
    if number_of_results == 0:
        return None
    # Find number of pages needed to dispaly results
    if number_of_results % entries_per_page == 0:
        number_of_pages = (number_of_results // entries_per_page)
    else:
        number_of_pages = (number_of_results // entries_per_page) + 1
    # Current page number
    current_page = 1
    # Variables to determine which games to print based on what page we are on
    first_entry_splice = 0
    final_entry_splice = entries_per_page

    # Printing loop
    while True:
        # print results for current page
        print_search_results(games[first_entry_splice:final_entry_splice], current_page, number_of_pages, number_of_results)
        # Gets user input (returns either A, D, C, or game_tuple)
        user_input = input_for_search(games, current_page, number_of_pages)
        # Next page
        if user_input == "D":
            first_entry_splice += entries_per_page
            final_entry_splice += entries_per_page
            current_page += 1
        # Previous page
        elif user_input == "A":
            first_entry_splice -= entries_per_page
            final_entry_splice -= entries_per_page
            current_page -= 1
        # Quit search
        elif user_input == "C":
            return 1
        # user selected a game
        else:
            # Rename variable for clarity
            game_tuple = user_input
            # Create instance of game and then print detailed information
            videogame = create_game_instance(game_tuple[2])
            # Loop to get user input
            while True:
                # Print Details and ask if user would like to add to a list
                videogame.pretty_print_details()
                user_choice = input(f"Enter 1 to add {game_tuple[0]} to one of your lists, or 2 to go back: ")
                # Make sure the user inputted an int
                try:
                    user_choice = int(user_choice)
                except:
                    print("Invalid input, please only enter '1' or '2'")
                    continue
                # If user wanted to add to a list
                if user_choice == 1:
                    # Get their menu choice (returns an int or None)
                    menu_choice = add_to_list_menu(game_tuple)
                    # If returned an int, add it to the respective list, and then break
                    if menu_choice:
                        list_options = {1:"Playing", 2:"Backlog", 3:"Completed", 4:"Dropped"}
                        print(list_options[menu_choice])
                        # NEED TO ADD ADD TO LIST METHOD
                    # if returned None, then just break
                    break
                # User entered 2 to exit & go back to search
                elif user_choice == 2:
                    break
                else:
                    print("Invalid input, please only enter '1' or '2'")

# Creates an instance of the Game class
# Takes in a game id, searches either the local database or queries the API for the game's data
# Returns an instance of the Game class with all its attributes
def create_game_instance(game_id):
    # Create instance
    videogame = Game()
    if in_local_database():
        pass
    else:
        # Query the API for the data for a game
        game_data = get_game_data(game_id)
        # Add the data to the created class
        videogame.add_api_data(game_data)
    return videogame

# Function returns True if game is in local database, false if not
def in_local_database():
    return False

def main_loop():
    while True:
        search_term = input("Enter your search term (or 'x' to exit): ")
       # search_term = "silent hill"
        # exit condition
        if search_term.lower() == "x":
            print("Exiting search... ")
            break
        # get search results from API
        search_results = game_search(search_term)
        # If no data was received from API request, quit search
        if search_results == None:
            return
        # If search returned 0 results, then loop back to ask user for input again
        if results_loop(search_results) == None:
            print(f"No results for '{search_term}'")
            continue

main_loop()