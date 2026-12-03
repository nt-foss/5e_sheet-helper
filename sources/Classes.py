# Barbarian Bard Cleric Druid Fighter Monk Paladin Ranger Rogue Sorcerer Warlock Wizard
# standard array: 15, 14, 13, 12, 10, 8

def Barbarian():
    print("""

    """)

def Bard():
    print("""

    """)

def Cleric():
    print("""

    """)
    #domains:
    # knowledge
    # life
    # light
    # nature
    # tempest
    # trickery
    # war

def Druid():
    print("""

    """)

def Fighter():
    print("""

    """)

def Monk():
    print("""

    """)

def Paladin():
    print("""

    """)

def Ranger():
    print("""

    """)

def Rogue():
    print("""

    """)

def Sorcerer():
    print("""

    """)
    #sorcerous origin
    # draconic bloodline
        # draconic ancestry
    # wild magic

def Warlock():
    print("""

    """)
    #otherworldy patron
    # the archfey
    # the fiend
    # the great old one

def Wizard():
    print("""

    """)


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