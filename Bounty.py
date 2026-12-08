import random
from game_utils import Player, Enemy
from constants import RPS_MAP

MYSTERIOUS_KEY_PRICE = 20
STREAK_ACCESSORY_DMG_BONUS = 3
SECRET_RPS_CODE = "oracle"

# Randomized pool of regular enemies: (name, health, min_damage, max_damage)
ENEMY_POOL = [
    ("Clarg'ar", 6, 1, 3),
    ("Goblin Skirmisher", 5, 1, 2),
    ("Stone Golem", 10, 2, 4),
    ("Shadow Bandit", 7, 2, 3),
    ("Swamp Stalker", 8, 1, 4),
    ("Juan", 3, 1, 7)
]

DAN_ART = r"""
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
        print(DAN_ART)
        return Enemy(
            name="Dan the Python Lord",
            health=40,
            min_damage=3,
            max_damage=7,
        )

    name, health, min_dmg, max_dmg = random.choice(ENEMY_POOL)
    return Enemy(
        name=name,
        health=health,
        min_damage=min_dmg,
        max_damage=max_dmg,
    )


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

    if enemy.name == "Dan the Python Lord":
        bonus_gold = 10
        player.money += bonus_gold
        print(f"You claimed Dan the Python Lord's secret hoard: +{bonus_gold} bonus gold!")
        print("The shadow over the arena lifts—bring the Crown to seal your secret ending!")


def reset_win_streak(player: Player):
    """Reset the consecutive battle win streak."""
    player.win_streak = 0