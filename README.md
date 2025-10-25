# Odd-even-cricket-game

A simple command-line interface (CLI) game written in Python simulating a basic **"Odd/Even" toss cricket match** between the user and the computer. The user and computer throw numbers between 1 and 6. The game continues until a number is matched ("out").

## 🎮 How to Play

The game follows a simple sequence of Toss, First Innings, and Second Innings.

### 1. The Toss
* You choose **'even' or 'odd'**.
* You throw a number (1-6).
* The computer randomly throws a number (1-6).
* The sum of the two numbers determines the winner of the toss (if the sum matches your 'even'/'odd' choice).

### 2. Choosing Bat/Ball
* **If you win the toss:** You choose to **'bat' or 'ball'**.
* **If you lose the toss:** The computer randomly chooses between batting (1) or bowling (2). *(Note: The script handles the choice internally even if the computer's choice is represented by numbers 1 or 2.)*

### 3. Gameplay (Innings)
* **Batting:** You and the computer enter a number (1-6). If the numbers are **different**, your number is added to the score.
* **Out:** If your number **matches** the computer's number, you are out, and the innings ends.
* **Chasing:** The second team to bat must score 1 more run than the first team's score.

### 4. Winning/Losing
* **If Batting Second:** You win if your score reaches the target. You lose if you get out before reaching the target.
* **If Bowling Second:** You win if you get the computer out before it reaches the target. You lose if the computer reaches the target.

## ⚙️ Project File

| `oddeven.py` | The complete game script. It contains the logic for the toss, handling user input (1-6), calculating the total, determining outs, and declaring the winner. It also includes basic error handling for non-numeric input. |

## ▶️ How to Run

1.  Ensure you have Python installed.
2.  Save the script as `oddeven.py`.
3.  Open your terminal or command prompt in the directory where you saved the file.
4.  Run the script:

```bash
python oddeven.py
