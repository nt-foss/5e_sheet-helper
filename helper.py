from sources.Races import Dwarf # my file manager fucked up the order of the playable races
from sources.Races import racefunction
from sources.Classes import Barbarian, Bard, Cleric, Druid, Fighter, Monk, Paladin, Ranger, Rogue, Sorcerer, Warlock, Wizard
from sources.Classes import classfunction
from sources.Backgrounds import Acolyte # Charlatan Criminal Entertainer FolkHero GuildArtisan Hermit Noble Outlander Sage Sailor Soldier Urchin
from sources.Backgrounds import backgroundfunction
import inquirer

# all spaghetti code you see was written by hand, not ai
# if something looks inefficient, its either because i dont know how to do it better, or bc it made it more readable (for myself)

# Source - https://stackoverflow.com/a/37567304
race_prompt = [
  inquirer.List('race_choice',
                message="Pick your race",
                choices=['Dwarf', 'Elf', 'Halfling', 'Human', 'Dragonborn', 'Gnome', 'Half-Elf', 'Half-Orc', 'Tiefling'],
            ),
]
class_prompt = [
  inquirer.List("class_choice",
                message="Pick your class",
                choices=['Barbarian', 'Bard', 'Cleric', 'Druid', 'Fighter', 'Monk', 'Paladin', 'Ranger', 'Rogue', 'Sorcerer', 'Warlock', 'Wizard'],
            ),
]
background_prompt = [
  inquirer.List("background_choice",
                message="Pick your background",
                choices=['Acolyte', 'Charlatan', 'Criminal', 'Entertainer', 'Folk Hero', 'Guild Artisan', 'Hermit', 'Noble', 'Outlander', 'Sage', 'Sailor', 'Soldier', 'Urchin'],
            ),
]


print()
chosen_race = inquirer.prompt(race_prompt)
chosen_class = inquirer.prompt(class_prompt)
chosen_background = inquirer.prompt(background_prompt)

# --- these function calls explained incase nate forgets ---
# function that converts inquirer dictionary value to associated function, the result from inquirer, the inquirer dictionary value.
racefunction[chosen_race["race_choice"]]()
classfunction[chosen_class["class_choice"]]()
backgroundfunction[chosen_background["background_choice"]]()
print()

