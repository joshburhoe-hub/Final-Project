import random
from game_utils import Player, Enemy
from constants import RPS_MAP

MYSTERIOUS_KEY_PRICE = 20
STREAK_ACCESSORY_DMG_BONUS = 3
SECRET_RPS_CODE = "oracle"
BOSS_NAME = "Dan the Python Lord"
BOSS_STAGE_2_HP = 14
BOSS_STAGE_2_MIN_DMG = 4
BOSS_STAGE_2_MAX_DMG = 7

# Randomized pool of regular enemies: (name, health, min_damage, max_damage)
ENEMY_POOL = [
    ("Clarg'ar", 6, 1, 3),
    ("Goblin Skirmisher", 5, 1, 2),
    ("Stone Golem", 10, 2, 4),
    ("Shadow Bandit", 7, 2, 3),
    ("Swamp Stalker", 8, 1, 4),
    ("Juan", 1, 5, 9) 
]

DAN_STAGE_1_ART = r"""
           _..------.._
         .'  _      _  '.
        /   (o)    (o)   \
       |     __    __     |
       |    /  \__/  \    |
        \   \__/    \__/   /
         '.   \______/   .'
           '---.____.---'
             / /|    |\ \
            / / |    | \ \
           / /  |    |  \ \
          (_/   |    |   \_)
                |____|
                /    \
               |      |
"""

DAN_STAGE_2_ART = r"""
                     .-------.
                   .'  _   _  '.
                  /   (x) (x)   \
                 |     __v__     |
                 |    / /| |\ \    |
                  \  / / | | \ \  /
                   '._/  | |  \_.'
                     `---| |---`
                    .----' '----.
                  .'  /  | |  \  '.
                 /   /   | |   \   \
                /   /   _| |_   \   \
               |   |   /     \   |   |
               |   |  |  / \  |  |   |
                \  \  | |   | |  /  /
                 \  \ | |   | | /  /
                  '. \_/  | |  \_/ .'
                    `-----' '-----`
                          | |
                        _/   \_
                       /       \
                      /  /   \  \
                     /  /     \  \
                    (__/       \__)
"""

KEY_ART = r"""
    .--.
   /    \
  |  ()  |
   \    /
    '--'
     ||
     ||==[]
     ||
"""

STREAK_ART = r"""
    ROCK             PAPER            SCISSORS
    ____             _____            \   /
   /    \           /     \            \ /
  |      |         |       |            X
   \____/          |_______|           / \
                                      /   \
"""


def init_secrets(player: Player):
    """Attach secret tracking attributes to a Player instance."""
    player.win_streak = 0
    player.has_mysterious_key = False
    player.has_streak_accessory = False
    player.used_oracle_code = False


def show_secret_shop_hint(player: Player):
    """Display the hidden shop option if the player hasn't bought the key yet."""
    if not getattr(player, "has_mysterious_key", False):
        print(f'(Psst... a hidden "6" option whispers of a Mysterious Key - {MYSTERIOUS_KEY_PRICE} gold)\n')


def buy_mysterious_key(player: Player):
    """Handle purchasing the secret Mysterious Key in the store."""
    if getattr(player, "has_mysterious_key", False):
        print("You already hold the Mysterious Key.")
    elif player.money >= MYSTERIOUS_KEY_PRICE:
        player.pay_gold(MYSTERIOUS_KEY_PRICE)
        player.has_mysterious_key = True
        print(KEY_ART)
        print("You bought the Mysterious Key!")
        print("A dark presence stirs in the battlegrounds...")
    else:
        print("You do not have enough gold.")


def check_secret_ending(player: Player):
    """Trigger the secret ending text when buying the Crown with the Mysterious Key."""
    if getattr(player, "has_mysterious_key", False):
        print(KEY_ART)
        print("\n*** SECRET ENDING UNLOCKED ***")
        print(
            "With the Mysterious Key and the Crown united, you open the sealed "
            "vault of Ur and claim the True Sovereign's destiny!"
        )


def get_battle_enemy(player: Player) -> Enemy:
    """Return the secret final boss if holding the Mysterious Key, else a random enemy."""
    if getattr(player, "has_mysterious_key", False):
        print("\nThe Mysterious Key vibrates! A secret boss emerges from the abyss!")
        print(DAN_STAGE_1_ART)
        boss = Enemy(
            name=BOSS_NAME,
            health=50,
            min_damage=3,
            max_damage=7,
        )
        boss.second_stage_triggered = False
        return boss

    name, health, min_dmg, max_dmg = random.choice(ENEMY_POOL)
    return Enemy(
        name=name,
        health=health,
        min_damage=min_dmg,
        max_damage=max_dmg,
    )


def try_boss_second_stage(enemy: Enemy) -> bool:
    """
    Trigger Dan's second stage once when his HP reaches 0 or below.
    Returns True if the battle should continue into stage 2.
    """
    if (
        enemy.name == BOSS_NAME
        and enemy.health <= 0
        and not getattr(enemy, "second_stage_triggered", False)
    ):
        enemy.second_stage_triggered = True
        enemy.health = BOSS_STAGE_2_HP
        enemy.min_damage = BOSS_STAGE_2_MIN_DMG
        enemy.max_damage = BOSS_STAGE_2_MAX_DMG
        print(DAN_STAGE_2_ART)
        print("\n*** STAGE 2: DAN UNLEASHES HIS TRUE FORM! ***")
        print(
            f"{enemy.name} channels the Mysterious Key and rises again with "
            f"{enemy.health} HP and {enemy.min_damage}-{enemy.max_damage} damage!"
        )
        return True

    return False


def try_oracle_code(player: Player, enemy: Enemy, enemy_rps_choice: int, raw_choice: str) -> bool:
    """
    Check if raw_choice is the one-time secret peek code.
    Returns True if handled as the secret code, False otherwise.
    """
    if raw_choice != SECRET_RPS_CODE:
        return False

    if not getattr(player, "used_oracle_code", False):
        player.used_oracle_code = True
        print(f"\n[SECRET PEEK] {enemy.name} is getting ready to throw {RPS_MAP[enemy_rps_choice]}!\n")
    else:
        print("You already used your one-time secret peek!")
    return True


def handle_secret_victory(player: Player, enemy: Enemy):
    """Track 3-win streak accessory and secret boss defeat rewards."""
    current_streak = getattr(player, "win_streak", 0) + 1
    player.win_streak = current_streak

    if current_streak >= 3 and not getattr(player, "has_streak_accessory", False):
        player.has_streak_accessory = True
        player.update_min_dmg(STREAK_ACCESSORY_DMG_BONUS)
        player.update_max_dmg(STREAK_ACCESSORY_DMG_BONUS)
        print(STREAK_ART)
        print("\n*** SECRET ACCESSORY UNLOCKED: Hand of the Untouchable! ***")
        print(
            f"For winning {current_streak} battles in a row, your min and max damage "
            f"each increased by {STREAK_ACCESSORY_DMG_BONUS}!"
        )

    if enemy.name == BOSS_NAME:
        bonus_gold = 10
        player.money += bonus_gold
        print(f"You claimed {BOSS_NAME}'s secret hoard: +{bonus_gold} bonus gold!")
        print("The shadow over the arena lifts—bring the Crown to seal your secret ending!")


def reset_win_streak(player: Player):
    """Reset the consecutive battle win streak."""
    player.win_streak = 0