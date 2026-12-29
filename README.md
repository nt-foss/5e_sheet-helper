# D&D 5e Sheet Helper
This is a CLI program that gives you the info you need to quickly fill out (level 1) character sheets for D&D - based on user input of Race, Class and Background.

this program is built for the 5th edition of D&D, and is mainly based around the info and choices available in the 2014 PHB.

### Source Setup (Bash)
Below is a Bash command chain to setup this repo on your own system.
```sh
git clone https://github.com/nt-foss/5e_sheet-helper && cd 5e_sheet-helper && python3 -m venv .venv && source .venv/bin/activate && pip install inquirer
```
Requires the 'python3' and 'python3-pip' packages. (you may also need 'python3-venv' if you're on a debian-based distro)
