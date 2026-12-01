# Barbarian Bard Cleric Druid Fighter Monk Paladin Ranger Rogue Sorcerer Warlock Wizard
# standard array: 15, 14, 13, 12, 10, 8

def Barbarian():
    print("BARB DESC")

def Bard():
    print("BARD DESC")

def Cleric():
    print("CLERIC DESC")
    #domains:
    # knowledge
    # life
    # light
    # nature
    # tempest
    # trickery
    # war

def Druid():
    print("DRUID DESC")

def Fighter():
    print("FIGHTER DESC")

def Monk():
    print("MONK DESC")

def Paladin():
    print("PALADIN DESC")

def Ranger():
    print("RANGER DESC")

def Rogue():
    print("ROGUE DESC")

def Sorcerer():
    print("SORCERER DESC")
    #sorcerous origin
    # draconic bloodline
        # draconic ancestry
    # wild magic

def Warlock():
    print("WARLOCK DESC")
    #otherworldy patron
    # the archfey
    # the fiend
    # the great old one

def Wizard():
    print("WIZARD DESC")


# converting the string input from inquirer to their respective functions
classfunction = {
  "Barbarian": Barbarian,
  "Bard": Bard,
  "Cleric": Cleric,
  "Druid": Druid,
  "Fighter": Fighter,
  "Monk": Monk,
  "Paladin": Paladin,
  "Ranger": Ranger,
  "Rogue": Rogue,
  "Sorcerer": Sorcerer,
  "Warlock": Warlock,
  "Wizard": Wizard,
}