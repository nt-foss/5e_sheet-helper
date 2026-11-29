#from sources.Races import 
#from sources.Classes import 
#from sources.Backgrounds import 
import inquirer

# all spaghetti code you see was written by hand, not ai

# Source - https://stackoverflow.com/a/37567304
# Posted by Khopa
# Retrieved 2026-11-29, License - CC BY-SA 3.0
race_prompt = [
  inquirer.List('race_choice',
                message="Pick your race",
                choices=['Dwarf', 'Elf', 'Halfling', 'Human', 'Dragonborn', 'Gnome', 'Half-Elf', 'Half-Orc', 'Tiefling'],
            ),
]
class_prompt = [
  inquirer.List('class_choice',
                message="Pick your class",
                choices=['Barbarian', 'Bard', 'Cleric', 'Druid', 'Fighter', 'Monk', 'Paladin', 'Ranger', 'Rogue', 'Sorcerer', 'Warlock', 'Wizard'],
            ),
]
background_prompt = [
  inquirer.List('background_choice',
                message="Pick your background",
                choices=['Acolyte', 'Charlatan', 'Criminal', 'Entertainer', 'Folk Hero', 'Guild Artisan', 'Hermit', 'Noble', 'Outlander', 'Sage', 'Sailor', 'Soldier', 'Urchin'],
            ),
]

print()
inquirer.prompt(race_prompt)
print()
inquirer.prompt(class_prompt)
print()
inquirer.prompt(background_prompt)
print()

# then the program will call defs from the files in the 'sources' folder, to print out instructions for each choice.
# might add functionality for printing out to a .txt file