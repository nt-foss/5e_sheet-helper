#from sources.Races import 
#from sources.Classes import 
#from sources.Backgrounds import 
import inquirer

# all spaghetti code you see was written by hand, not ai


# Source - https://stackoverflow.com/a/37567304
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

inquirer.prompt(race_prompt)
inquirer.prompt(class_prompt)
inquirer.prompt(background_prompt)
