# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================
# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================
import sys
import random

from game_utils import Player, Enemy
from text import (
    FIGHT_RUN_MESSAGE,
    VALID_FIGHT_RUN_CHOICES,
    FIGHT_RUN_REPEAT_MESSAGE,
    RPS_MESSAGE,
    VALID_RPS_CHOICES,
    RPS_REPEAT_MESSAGE,
)
from constants import RPS_MAP
from secrets import (
    get_battle_enemy,
    try_oracle_code,
    handle_secret_victory,
    reset_win_streak,
)


#######################################################
# HELPERS
#######################################################

def check_if_win_or_dead(
    player: Player,
    enemy: Enemy
) -> tuple[bool, str]:
    """
    Check whether the battle has ended.

    The battle is over when either:
    - the enemy's health is 0 or less
    - the player's health is 0 or less

    Returns:
        A tuple containing:
        - a Boolean indicating whether the fight is over
        - a string identifying the winner

        The winner should be:
        - "player" if the enemy has been defeated
        - "enemy" if the player has been defeated
        - an empty string if the battle is still continuing
    """
    fights_over = False
    winner = ""

    if enemy.health <= 0:
        fights_over = True
        winner = "Player"

    elif player.health <= 0:
        fights_over = True
        winner = "Enemy"

    return fights_over, winner


def fight_or_run(player: Player, enemy: Enemy) -> str:
    """
    Ask the player whether they want to fight or run.

    The function should:
    1. Display the fight-or-run message.
    2. Include the enemy's name in the message.
    3. Include the player's current health in the message.
    4. Ask the player to choose whether to fight or run.
    5. Validate the player's choice.
    6. Continue asking until a valid choice is entered.
    7. Return the valid choice.

    Args:
        player: The Player object representing the current player.
        enemy: The Enemy object representing the current enemy.

    Returns:
        The player's validated fight-or-run choice as a string.
    """
    fight_message = FIGHT_RUN_MESSAGE
    fight_message = fight_message.replace("~ENEMYNAME~", f"{enemy.name}")
    fight_message = fight_message.replace("~HEALTH~", f"{player.health}")

    fight_run_choice = input(fight_message)

    while fight_run_choice not in VALID_FIGHT_RUN_CHOICES:
        fight_run_choice = input(FIGHT_RUN_REPEAT_MESSAGE)

    return fight_run_choice


def determine_rps_winner(
    player_rps_choice: int,
    enemy_rps_choice: int
) -> int:
    """
    Determine the winner of one Rock-Paper-Scissors round.

    The choices use the following values:
    - 1 = Rock
    - 2 = Paper
    - 3 = Scissors

    The function should:
    1. Display the player's choice.
    2. Display the enemy's choice.
    3. Determine whether the player wins, loses, or draws.
    4. Display an appropriate message describing the result.

    Returns:
        1 if the player wins.
        2 if the enemy wins.
        3 if the round is a draw.
        note we are returning integers not strings.
    """
    player_choice_text = RPS_MAP[player_rps_choice]
    enemy_choice_text = RPS_MAP[enemy_rps_choice]

    print()
    print(f"You picked: {player_choice_text}")
    print(f"They picked: {enemy_choice_text}")
    print()

    if player_choice_text == enemy_choice_text:
        print(f"You both chose {player_choice_text}")
        return 3

    elif (
        (player_rps_choice == 1 and enemy_rps_choice == 3)
        or (player_rps_choice == 2 and enemy_rps_choice == 1)
        or (player_rps_choice == 3 and enemy_rps_choice == 2)
    ):
        print(
            f"You win! {player_choice_text} "
            f"beats {enemy_choice_text}!"
        )
        return 1

    else:
        print(
            f"You lose! {enemy_choice_text} "
            f"beats {player_choice_text}"
        )
        return 2


def handle_outcome(
    rps_outcome: int,
    player: Player,
    enemy: Enemy
):
    """
    Apply damage based on the result of a Rock-Paper-Scissors round.

    If the player wins:
    - Generate a random amount of damage between the player's
      minimum and maximum damage.
    - Apply that damage to the enemy.
    - Display the amount of damage dealt.

    If the enemy wins:
    - Generate a random amount of damage between the enemy's
      minimum and maximum damage.
    - Apply that damage to the player.
    - Display the amount of damage taken.

    If the round is a draw:
    - No damage should be dealt.

    Args:
        rps_outcome: The result of the Rock-Paper-Scissors round.
        player: The Player object representing the current player.
        enemy: The Enemy object representing the current enemy.
    """
    if rps_outcome == 1:
        dmg_amount = random.randint(
            player.min_damage,
            player.max_damage
        )
        print(f"You deal {dmg_amount} damage to the enemy!")
        enemy.take_damage(dmg_amount)

    elif rps_outcome == 2:
        dmg_amount = random.randint(
            enemy.min_damage,
            enemy.max_damage
        )
        print(f"You take {dmg_amount} damage!")
        player.take_damage(dmg_amount)

    elif rps_outcome == 3:
        pass


def rps(player: Player, enemy: Enemy) -> int:
    """
    Run one Rock-Paper-Scissors round.

    The function should:
    1. Ask the player to choose Rock, Paper, or Scissors.
    2. Validate the player's choice.
    3. Convert the player's valid choice to an integer.
    4. Generate the enemy's choice.
    5. Determine the winner using determine_rps_winner().
    6. Return the result of the round.

    Args:
        player: The Player object representing the current player.
        enemy: The Enemy object representing the current enemy.

    Returns:
        1 if the player wins.
        2 if the enemy wins.
        3 if the round is a draw.
    """
    enemy_rps_choice = enemy.rps_choice()
    player_rps_choice = input(RPS_MESSAGE).strip().lower()

    while player_rps_choice not in VALID_RPS_CHOICES:
        if try_oracle_code(player, enemy, enemy_rps_choice, player_rps_choice):
            player_rps_choice = input(RPS_MESSAGE).strip().lower()
        else:
            player_rps_choice = input(RPS_REPEAT_MESSAGE).strip().lower()

    player_rps_choice = int(player_rps_choice)
    rps_outcome = determine_rps_winner(player_rps_choice, enemy_rps_choice)

    return rps_outcome


def flee():
    """
    Display a message indicating that the player fled the battle
    and returned to town.
    """
    print("You fled the battle and now live to fight another day!")


def defeat():
    """
    Handle the player losing the battle.

    The function should:
    1. Tell the player that their health reached zero.
    2. Display a game-over message.
    3. Pause until the player presses Enter.
    4. End the program.
    """
    print("Your health reached zero!")
    print("~GAME OVER~")

    input("Press enter to continue.")
    sys.exit()


def victory(player: Player, enemy: Enemy):
    """
    Handle the player winning the battle.

    The function should:
    1. Display a message identifying the defeated enemy.
    2. Generate a random gold reward from 5 through 10.
    3. Display the amount of gold earned.
    4. Add the gold reward to the player's money.

    Args:
        player: The Player object representing the current player.
        enemy: The defeated Enemy object.
    """
    print()
    print(f"You have defeated {enemy.name}!")

    gold = random.randint(5, 10)
    print(f"You gained {gold} gold!")

    player.money += gold
    handle_secret_victory(player, enemy)


#######################################################
# MAIN FUNCTION
#######################################################

def battle(player: Player):
    """
    Run one complete battle encounter.

    The function should:
    1. Create an Enemy named "Clarg'ar" with:
       - 6 health
       - minimum damage of 1
       - maximum damage of 3
    2. Ask the player once whether they want to fight or run.
    3. If the player runs:
       - call flee()
       - end the battle
    4. If the player fights:
       - repeatedly play Rock-Paper-Scissors rounds
       - apply the result of each round
       - check whether the player or enemy has been defeated
    5. If the player chooses to fight, continue until either the player or enemy has health of 0 or less.
    6. If the player is defeated, call defeat().
    7. If the enemy is defeated, call victory().
    8. Pause before returning to the town.

    Args:
        player: The Player object representing the current player.
    """
    enemy = get_battle_enemy(player)
    fight_run_choice = fight_or_run(player, enemy)

    fights_over = False
    winner = ""

    while not fights_over:
        if fight_run_choice == "1":
            rps_outcome = rps(player, enemy)
            handle_outcome(rps_outcome, player, enemy)

        elif fight_run_choice == "2":
            reset_win_streak(player)
            flee()
            fights_over = True
            break

        fights_over, winner = check_if_win_or_dead(player, enemy)

        if not fights_over:
            input("Press Enter to continue...")

    if winner == "Player":
        victory(player, enemy)

    elif winner == "Enemy":
        reset_win_streak(player)
        defeat()

    input("Press Enter to continue...")