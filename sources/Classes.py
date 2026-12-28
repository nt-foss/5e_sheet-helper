# Barbarian Bard Cleric Druid Fighter Monk Paladin Ranger Rogue Sorcerer Warlock Wizard
# standard array: 15, 14, 13, 12, 10, 8

# NOTE:
# when i copy and paste segments from the PHB, it often has alot of spelling errors (since its a .PDF and its not true highlightable text)
# i try to catch them but there might be some silly ones that slip through!

def Barbarian():
    print("""
    ====================== Barbarian ======================

    Proficiency Bonus: +2
    Recommended Standard Array:
    15-Str  13-Dex  14-Con  8-Int 12-Wis  10-Cha

    CLASS FEATURES:
    HIT POINTS
        Hit Dice: ld12 per barbarian levei
        Hit Points at 1st LeveI: 12 + your Constitution modifier
        Hit Points at Higher LeveIs: ld12 (or 7) + your
        Constitution modifier per barbarian leveI after 1st

    PROFICIENCIES
        Armor: Light armor, medium armor, shields
        Weapons: Simple weapons, martial weapons
        Tools: None
        Saving Throws: Strength, Constitution
        Skills: Choose two from Animal Handling, Athletics,
        Intimidation, Nature, Perception, and Survival

    EQUIPMENT
        You start with the following equipment, in addition to
        the equipment granted by your background:
        (a) a greataxe or (b) any martial melee weapon
        (a) two handaxes or (b) any simple weapon
        An expiorer's pack and four javelins

    UNARMORED DEFENSE
        While you are not wearing any armor, your Armor Class
        equals 10 + your Dexterity modifier + your Constitution
        modifier. Vou can use a shield and still gain this benefit.
    
    RAGE (2 uses per long rest)
        you can enter a rage as a bonus action.
        if you aren't wearing heavy armour:   
        
            - Vou have advantage on Strength checks and Strength
            saving throws.

            - When you make a melee weapon attack using
            Strcngth, you gain a bonus to the damage roll that
            increases as you gain leveis as a barbarian, as shown
            in the Rage Damage column of the Barbarian table.

            - You have resistance to bludgeoning, piercing, and
            slashing damage.

            - If you are able to cast spells, you ean't cast them or
            concentrate on them while raging.

            - Your rage lasts for 1 minute. It ends early if you are
            knocked unconscious or if your turn ends and you
            haven't attacked a hostile creature since your last turn
            or taken damage since then. You can also end your rage
            on your turn as a bonus action.

    -PAGE.47
    """)

def Bard():
    print("""
    ====================== Bard ======================

    Proficiency Bonus: +2
    Recommended Standard Array:
    8-Str  14-Dex  13-Con  10-Int 12-Wis  15-Cha

    CLASS FEATURES:
    HIT POINTS
        Hit Dice: 1d8 per bard levei
        Hit Points at 1st LeveI: 8 + your Constitution modifier
        Hit Points at Higher LeveIs: 1d8 (or 5) + your
        Constitution modifier per bard level after 1st

    PROFICIENCIES
        Armor: Light armor
        Weapons: Simple weapons, hand crossbows,
        longswords, rapiers, shortswords
        Tools: Three musical instruments of your choice
        Saving Throws: Dexterity, Charisma
        Skills: Choose any three
    
    EQUIPMENT
        You start with the following equipment, in addition to
        the equipment granted by your background:
        (a) a rapier, (b) a longsword, or (c) any simple weapon
        (a) a diplomat's pack or (b) an entertainer's pack
        (a) a lute or (b) any other musical instrument
        Leather armour and a dagger

    CANTRIPS/SPELLS
        You know two cantrips of your choice from the bard
        spell list.

        You know four 1st-level spells of your choice from the
        bard spell list.

            Spell save DC ~ 8 + your proficiency bonus +
            your Charisma modifier
            
            Spell attack modifier ~ your proficiency bonus +
            your Charisma modifier

    BARDIC INSPIRATION (d6)
        use a bonus action on your turn to choose
        one creature other than yourself within 60 feet ofyou
        who can hear YOU. That creature gains one Bardic
        Inspiration die, a d6.

        Once within the next 10 minutes, the crealure can roll
        the die and add the number rolled to one ability check,
        attack roll, ar saving throw it makes. 
    
        A creature can have only one Bardic Inspiration die at a time.

        You can use this feature a number of times equal
        to your Charisma modifier (a minimum of once). You
        regain any expended uses when you finish a long rest.
        
    -PAGE.52
    """)
#TODO: link bard spellsheet page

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