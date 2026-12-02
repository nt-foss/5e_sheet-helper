# Barbarian Bard Cleric Druid Fighter Monk Paladin Ranger Rogue Sorcerer Warlock Wizard
# standard array: 15, 14, 13, 12, 10, 8

def Barbarian():
    print("""
    =======================================
                BARBARIAN CLASS
    =======================================

    Recommended Standard Array:
    15 Str, 13 Dex, 14 Con, 8 Int, 12 Wis, 10 Cha.
        (See 'modifiers.png' in /resources to calculate your ability modifiers.)

        Saving Throws:
        Proficient in Strength / Constitution
           (Your saving throw modifiers are the same as your ability modifier, unless you're proficient.)

        Skills:
        Choose two for proficiency: Animal Handling, Athletics, Intimidation, Nature, Perception, Survival.
            (Your skill modifiers are the same as your ability modifier, unless you're proficient.)

    Equipment:
    "(a) a greataxe or (b) any martial melee weapon
     (a) two handaxes or (b) any simple weapon
     An expiorer's pack and four javelins"
     - PHB

        AC:
        No armour at level 1, AC = 10 + Dex/Con (thanks to unarmoured defense)

        Hit Points:
            Hit Dice: ld12
            Hit Points: 12 + Constitution modifier

    Other Proficiencies:
    Armor: Light armor, medium armor, shields
    Weapons: Simple weapons, martial weapons
    Tools: None

    Other Class Features/Traits:
        - Unarmoured Defense
        - Rage
    """)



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