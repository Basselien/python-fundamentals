def character_stats(name, level,base_attack, base_defense):
    if level <= 0:
        return "Level must be greater than zero."
    final_attack = base_attack * level 
    final_defense = base_defense * level
    return f"{name} - Level: {level}, Attack: {final_attack}, Defense : {final_defense}"
print(character_stats("Warrior", 5, 10, 8))

def party_status(party):
    if len(party) == 0:
        return "Party cannot be empty."
    return f"{party[0]}: Alive | {party[1]}: Alive | {party[2]}: Alive"
print(party_status(['Warrior', 'Mage', 'Rogue']))

def calculate_damage(attack, defense):
    if attack < 0 or defense <0:
        return 0 
    final_damage = attack - defense
    if final_damage < 0:
        return 0
    return final_damage
print(calculate_damage(20, 5))

def is_alive(hp):
    return hp > 0
print(is_alive(10))

def battle(player_hp, enemy_hp, player_attack, enemy_attack, player_defense, enemy_defense):
    if player_hp <= 0 or enemy_hp <=0:
        return "Death is inevitable."
    round_count = 1
    while is_alive(player_hp) and is_alive(enemy_hp):
        player_damage = calculate_damage(player_attack, enemy_defense)
        enemy_damage = calculate_damage(enemy_attack, player_defense)
        player_hp = player_hp - enemy_damage
        enemy_hp = enemy_hp - player_damage
        print(f"Round {round_count}: Player HP: {player_hp}, enemy_HP: {enemy_hp}")
        round_count += 1
    if is_alive(player_hp):
             return "Player wins!"
    else:
        return "Enemy wins!"
print(battle(100,90,15,10,5,3))

def create_character(name, hp, attack, defense):
    character = {
        "name": name,
        "hp": hp,
        "attack": attack,
        "defense": defense
    }
    return character
print(create_character("Dauphin", 100, 20, 10))

def display_character(character):
    return f"{character['name']} | HP: {character['hp']} | Attack: {character['attack']} | Defense: {character['defense']}"
print(display_character(create_character("Dauphin", 100, 20, 10)))

class Character:
    def __init__(self, name, hp, attack, defense):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.defense = defense

    def display(self):
        return f"{self.name} | HP: {self.hp} | Attack: {self.attack} | Defense: {self.defense}"

    def take_damage(self, damage):
        self.hp = self.hp - damage
        if self.hp < 0:
            self.hp = 0
        print(f"{self.name} took {damage} damage! HP: {self.hp}")

    def is_alive(self):
        return self.hp > 0
Bellator = Character("Bellator", 100, 20, 10)
print(Bellator.display())
Bellator.take_damage(10)
print(Bellator.is_alive())

                    