#******************************************************************************
# Author:           Noelle Landauer
# Lab:              Lab 5 - "Survival Garden" version 3
# Date:             11.28.21
# Description:      Game to determine how much of 12 crops to plant
#                   to produce enough calories, protein and fat
#                   for 1 person in 1 year on maximum 1/10 acre
# Input:            * Square feet of total garden space to plant
#                   * Square feet to plant of each of 12 crops
# Output:           Table with yield (lbs), calories, protein, fat
#                     of each crop and totals.
#                   Calculates whether sufficient calories,
#                      protein & fat for 1 yr were grown.
# Sources:          * Lab 3 and 4 specifications
#                   * Python Language Companion (Gaddis)
#                   * Pseudocode to Python Guide
#                    * Starting out with Python (Gaddis)
#                   * Multiplying 2 lists stepwise:
#               https://stackoverflow.com/questions/10271484/
#                   * Formatting list to truncate & string
#                     https://www.geeksforgeeks.org/
#               python-ways-to-format-elements-of-given-list/
#                   * "How to Grow More Vegetables," John Jeavons
#                   * USDA FoodData Central
#                     https://fdc.nal.usda.gov/fdc-app.html
#******************************************************************************

#list length for all crop lists
CROP_NUMBER = 12

#Upper limit on garden size
GARDEN_MAX = 4000

# conversion constant between lbs and 100g increments (453g/lb)
LB_to_100G = 4.53

DAYS_IN_YEAR = 365

#Declare nutrition constants
CALORIE_SUFFICIENT = 2000
CALORIE_MINIMAL = 1600
PROTEIN_SUFFICIENT = 50
FAT_SUFFICIENT = 40
FAT_MINIMAL = 20

# tuple crop_string -  string names of crops including colon
crop_string = ('Beans: ','Carrots: ','Corn: ','Flaxseed: ','Kale: ','Lettuce: ','Onions: ','Potatoes: ','Quinoa: ','Winter Squash: ','Sunflower Seeds: ','Wheat: ')

# string of crop names spaced  for the results table
crop_string_len = ('Beans:          ', 'Carrots:        ', 'Corn:           ',
                   'Flaxseed:       ', 'Kale:           ', 'Lettuce:        ',
                   'Onions:         ', 'Potatoes:       ', 'Quinoa:         ',
                   'Winter Squash:  ', 'Sunflower Seeds:', 'Wheat:          ')

# Source - Jeavons medium yield, minus refuse adjustment
# Yield in lbs per square foot planted
yield_constant_med = (0.1, 1.23, 0.17, 0.04, 0.87, 1.29, 1.92, 1.7, 0.13, 0.76, 0.04, 0.1)

# Source: USDA FoodData Central (also for protein & fat)
kcal_content = (341, 41, 365, 534, 35, 13, 40, 77, 368, 34, 584, 331)
# BEAN_KCAL = 341       #FDC ID: 173734 black
# CARROT_KCAL = 41      #FDC ID: 170393
# CORN_KCAL = 365       #FDC ID: 170288
# FLAX_KCAL = 534       #FDC ID: 1100610
# KALE_KCAL = 35        #FDC ID: 168421
# LETTUCE_KCAL = 13     #FDC ID: 168431 red leaf
# ONION_KCAL = 40       #FDC ID: 170000
# POTATO_KCAL = 77      #FDC ID: 170026
# QUINOA_KCAL = 368     #FDC ID: 168874
# SQUASH_KCAL = 34      #FDC ID: 170489
# SUNFLWR_KCAL = 584    #FDC ID: 170562
# WHEAT_KCAL = 331      #FDC ID: 168891 soft red winter

# Declare PROTEIN content - grams per 100 grams of food
protein_content = (21.6, 0.9, 9.4, 18.3, 2.9, 1.3, 1.1, 2.1, 14.1, 1.0, 20.8, 10.4)

# Declare FAT content - grams per 100 grams of food
fat_content = (1.4, 0.2, 4.7, 42.2, 1.5, 0.2, 0.1, 0.1, 6.1, 0.1, 51.5, 1.6)

#get maximum growing space from user
# force user to repeat if they input anything but integer in corrcet range
def garden_size():
  while True:
    try:
      garden_space = int(input("How many square feet of garden space do you have available to plant? \nLimit 4000 sf: "))
    except ValueError:
      print("Please enter a whole number between 1 and 4000.")
      continue
    if not int(garden_space) in range(1, GARDEN_MAX + 1):
      print("Please enter a whole number between 1 and 4000.")
      continue
    return garden_space

# get crop_area for each crop
# Display "you have", room, "square feet left to plant" between each crop
# force user to repeat if they input anything but integer in corrcet range
def crop_area(garden_area):
  crop_space = [0] * CROP_NUMBER
  index = 0
  room = garden_area
  while True:
    try:
      while index in range(0, CROP_NUMBER):
        crop_space[index] = int(input(crop_string[index]))
        room = garden_area - sum(crop_space)
        if not room >= 0:
          print("You don't have that much space.")
    # sets room back to previous index
          room = garden_area - sum(crop_space) - crop_space[index]
          continue
        print("You have", room, "square feet left to plant.")
        index += 1
    except ValueError:
      print("Please enter a number between 0 and ", room)
      continue
    return crop_space

# multiply 2 lists stepwise
def multiply_2lists(list1, list2):
  list_result = []
  for index in range(0, CROP_NUMBER):
    list_result.append(list1[index] * list2[index])
  return list_result

# multiply crop_yield (lbs) list by nutrition_content list
# Results in mean nutrition yield per day
def nutrition_yield(crop_yield, nutrition_content):
  list_result = []
  for index in range(0, CROP_NUMBER):
    list_result.append((crop_yield[index] * nutrition_content[index] * LB_to_100G) / DAYS_IN_YEAR)
  return list_result

# truncates list elements to 0 decimals & returns as strings for printing
def truncate_0f(list):
  list_0f = []
  list_0f = ['{:.0f}'.format(index) for index in list]
  return list_0f

# truncates list elements to 1 decimal & returns as strings for printing
def truncate_1f(list):
  list_1f = []
  list_1f = ['{:.1f}'.format(index) for index in list]
  return list_1f

# print results table
def display_results(lbs_crop, kcal_crop, protein_crop, fat_crop, total_kcal, total_protein, total_fat):
  print()
  index = 0
  print("Crop               Total lbs    Calories/day   Protein g/day   Fat g/day")
  print("___________________________________________________________________")
  for index in range(0, CROP_NUMBER):
    print(crop_string_len[index], "    ", lbs_crop[index], "       ", kcal_crop[index], "          ", protein_crop[index],"          ", fat_crop[index])
  print("___________________________________________________________________")
  print("___________________________________________________________________")
  print("TOTAL:               NA         ", format(total_kcal, ',.0f'),"       ", format(total_protein, ',.1f'), "       ",format(total_fat, ',.1f'))
  print()

# Calculate if sufficient calories to survive
def sufficient_kcal(kcal_yield):
  if kcal_yield >= CALORIE_SUFFICIENT:
    print("You have grown enough calories to survive for one year!")
  elif kcal_yield >= CALORIE_MINIMAL and kcal_yield < CALORIE_SUFFICIENT:
    print("You have not grown quite enough calories for a healthy diet, but you will likely survive.")
  else:
    print("You did not grow sufficient calories, and are at risk for starvation.")
    print(" Try increasing high caloric density crops such as corn, beans or quinoa.")

# Calculate if sufficient protein
def sufficient_protein(protein_yield):
  print()
  if protein_yield >= PROTEIN_SUFFICIENT:
    print("You have grown a sufficient amount of protein for the year.")
  else:
    print("You have not grown enough protein. \n  Try increasing the amount of beans, quinoa or sunflower seeds.")

# Calculate if sufficient fat
def sufficient_fat(fat_yield):
  print()
  if fat_yield >= FAT_SUFFICIENT:
    print("You have grown an adequate amount of fat for the year (>20 percent of calories.")
  elif fat_yield >= FAT_MINIMAL and fat_yield < FAT_SUFFICIENT:
    print("You have grown enough fat for a very low-fat diet (10-20 percent of calories.)")
  else:
    print("You have grown a very low amount of fat. \n  Try increasing the amount of flax or sunflower seeds.")

def main():
  garden_space = 0
  total_kcal = 0.0
  total_protein = 0.0
  total_fat = 0.0
  repeat = ""

  crop_space = []
  lbs_crop = []
  kcal_crop = []
  protein_crop = []
  fat_crop = []

  # Display introduction
  print("After people begin to vegetable garden, they often wonder, \n'Can I grow all my own food in my backyard? How much space does it take?'")
  print("\nIt can be done if high calorie, high yielding crops are \nintensively planted.")
  print("\nIn this game, try to plant enough of a dozen crops -- all of which grow \nwell in the Pacific Northwest --  to feed 1 person for 1 year.")
  print("\nYou have a maximum of 1/10 of an acre (4000 square feet) to work with.")
  print("\nThe crops to choose from are:\nBeans \nCarrot \nCorn \nFlaxseed \nKale \nLettuce \nOnions \nPotatoes \nQuinoa \nWinter squash \nSunflower Seeds \nWheat")
  print("\nMany of these are high in carbohydrates, so getting enough \nprotein and fat is a priority.")
  print("Good luck!")
  print()

  # Get square feet of garden space from user
  garden_space = garden_size()

  # Fill list crop_space with square feet for each crop
  crop_space = crop_area(garden_space)

  # Fill list lbs_crop with total pounds yield for each crop
  lbs_crop = multiply_2lists(crop_space, yield_constant_med)

  # Fill list kcal_crop with calories/day for each crop
  kcal_crop = nutrition_yield(lbs_crop, kcal_content)

  # Fill list protein_crop with protein grams/day for each crop
  protein_crop = nutrition_yield(lbs_crop, protein_content)

  # Fill list fat_crop with fat grams/day for each crop
  fat_crop = nutrition_yield(lbs_crop, fat_content)

  # Add up total calories/day, protein/day, fat/day
  total_kcal = sum(kcal_crop)
  total_protein = sum(protein_crop)
  total_fat = sum(fat_crop)

  #convert lists to formatted strings, to shorten decimal places for printing
  lbs_crop = truncate_0f(lbs_crop)
  kcal_crop = truncate_0f(kcal_crop)
  protein_crop = truncate_1f(protein_crop)
  fat_crop = truncate_1f(fat_crop)

  # display crop results table
  display_results(lbs_crop, kcal_crop, protein_crop, fat_crop, total_kcal, total_protein, total_fat)

  # Sufficiency tests & messages
  sufficient_kcal(total_kcal)
  sufficient_protein(total_protein)
  sufficient_fat(total_fat)

  # Prompt user to play again
  while True:
    print()
    repeat = input("Would you you like to play again? (y/n): ").lower()
    if repeat == 'y':
      main()
    elif repeat == 'n':
      print("Thank you for playing!")
      break
    else:
      print("Please enter y or n.")
      continue

main()
