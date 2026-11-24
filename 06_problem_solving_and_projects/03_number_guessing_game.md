# Mini Project: Number Guessing Game

## Learning objectives

Build a small game using:

- Variables
- User input and type conversion
- `if` and `elif`
- A `while` loop
- A counter
- Optional functions as an extension

## Project brief

The computer has a secret number. The player keeps guessing until they find it.

For this beginner version, use a fixed secret number so the learner can focus on the game logic. Random numbers can be added as an extension.

## Requirements

1. Store a secret number in a variable.
2. Set an attempt counter to zero.
3. Ask the player to enter a guess.
4. Increase the attempt counter after each guess.
5. If the guess is too low, display "Too low".
6. If the guess is too high, display "Too high".
7. If the guess is correct, display a success message and the number of attempts.
8. Stop asking for guesses after the correct answer.

## Plan before coding

Pseudocode:

```text
START
    Set secret number
    Set attempts to zero

    REPEAT until the guess is correct
        Ask the player for a guess
        Increase attempts

        IF guess is lower than secret number
            Display "Too low"
        ELSE IF guess is higher than secret number
            Display "Too high"
        ELSE
            Display success message and attempts
END
```

## Starter code

Complete the missing parts.

```python
secret_number = 7
attempts = 0

while True:
    guess = int(input("Guess the number: "))
    attempts = attempts + 1

    # TODO: Check whether the guess is too low.

    # TODO: Check whether the guess is too high.

    # TODO: If the guess is correct, display the
    # number of attempts and stop the loop.
```

## Example run

```text
Guess the number: 4
Too low
Guess the number: 9
Too high
Guess the number: 7
Correct! You guessed it in 3 attempts.
```

## Test checklist

- [ ] A guess below 7 displays "Too low".
- [ ] A guess above 7 displays "Too high".
- [ ] A guess of 7 ends the game.
- [ ] The attempt count is correct.
- [ ] The program does not ask for another guess after winning.

## Extensions

1. Use `random.randint(1, 20)` to generate the secret number.
2. Limit the player to five attempts.
3. Display how many attempts are remaining.
4. Ask whether the player wants to play again.
5. Move the game logic into a function.

## Teaching notes

Start with the fixed number 7. Do not introduce randomness and replay logic at the same time as the basic loop. Once the learner can explain why the loop continues and when it stops, introduce one extension at a time.
