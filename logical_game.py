import random
import tkinter as tk
from tkinter import messagebox


MAX_ATTEMPTS = 7
BASE_MIN = 1
BASE_MAX = 100
RANGE_STEP = 50
COLOR_BLACK = "#1C1C1C"
COLOR_DARK_GREY = "#505050"
COLOR_ORANGE = "#FF9500"
COLOR_WHITE = "white"
COLOR_PANEL = "#2A2A2A"
COLOR_MUTED = "#BDBDBD"


class NumberGuessingGameGUI:
    """Tkinter GUI for the number guessing game."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Number Guessing Game")
        self.root.geometry("500x380")
        self.root.minsize(480, 360)
        self.root.resizable(True, True)
        self.root.configure(bg=COLOR_BLACK)

        self.round_number = 1
        self.min_num = BASE_MIN
        self.max_num = BASE_MAX
        self.secret_number = 0
        self.attempts_used = 0
        self.score = 0
        self.best_round_reached = 1
        self.round_active = True

        self._build_widgets()
        self.root.bind("<Configure>", self._handle_resize)
        self.root.bind("<Return>", self.submit_guess)
        self.root.bind("n", self.start_next_round)
        self.root.bind("N", self.start_next_round)
        self.root.bind("<Escape>", self.quit_game)
        self.start_new_round()

    def _build_widgets(self) -> None:
        container = tk.Frame(self.root, padx=22, pady=20, bg=COLOR_BLACK)
        container.pack(fill="both", expand=True)

        self.title_label = tk.Label(
            container,
            text="Number Guessing Challenge",
            font=("Arial", 16, "bold"),
            bg=COLOR_BLACK,
            fg=COLOR_WHITE,
        )
        self.title_label.pack(pady=(0, 4))

        self.subtitle_label = tk.Label(
            container,
            text="Beat each round in 7 attempts.",
            font=("Arial", 10),
            bg=COLOR_BLACK,
            fg=COLOR_MUTED,
        )
        self.subtitle_label.pack(pady=(0, 12))

        self.info_label = tk.Label(
            container,
            text="",
            font=("Arial", 11),
            bg=COLOR_BLACK,
            fg=COLOR_WHITE,
        )
        self.info_label.pack(pady=(0, 10))

        stats_panel = tk.Frame(container, bg=COLOR_PANEL, padx=12, pady=10)
        stats_panel.pack(fill="x", pady=(0, 12))

        self.attempts_label = tk.Label(
            stats_panel,
            text="",
            font=("Arial", 10),
            bg=COLOR_PANEL,
            fg=COLOR_WHITE,
            anchor="w",
            justify="left",
        )
        self.attempts_label.pack(fill="x")

        self.score_label = tk.Label(
            stats_panel,
            text="",
            font=("Arial", 11, "bold"),
            bg=COLOR_PANEL,
            fg=COLOR_ORANGE,
            anchor="w",
            justify="left",
        )
        self.score_label.pack(fill="x", pady=(6, 0))

        input_row = tk.Frame(container, bg=COLOR_BLACK)
        input_row.pack(fill="x", pady=(0, 10))

        tk.Label(
            input_row, text="Your guess:", font=("Arial", 11), bg=COLOR_BLACK, fg=COLOR_WHITE
        ).pack(side="left", padx=(0, 8))
        self.guess_entry = tk.Entry(
            input_row,
            width=12,
            font=("Arial", 11),
            bg=COLOR_DARK_GREY,
            fg=COLOR_WHITE,
            insertbackground=COLOR_WHITE,
            relief="flat",
        )
        self.guess_entry.pack(side="left", fill="x", expand=True)
        self.guess_entry.bind("<Return>", self.submit_guess)

        self.feedback_label = tk.Label(
            container,
            text="",
            font=("Arial", 11),
            bg=COLOR_BLACK,
            fg=COLOR_ORANGE,
            wraplength=380,
            justify="left",
        )
        self.feedback_label.pack(pady=(0, 12))

        button_row = tk.Frame(container, bg=COLOR_BLACK)
        button_row.pack(fill="x")

        self.guess_button = tk.Button(
            button_row,
            text="Submit Guess",
            command=self.submit_guess,
            font=("Arial", 11, "bold"),
            bg=COLOR_ORANGE,
            fg=COLOR_WHITE,
            activebackground=COLOR_ORANGE,
            activeforeground=COLOR_WHITE,
            relief="flat",
            padx=10,
            pady=6,
        )
        self.guess_button.pack(side="left", fill="x", expand=True)

        self.new_round_button = tk.Button(
            button_row,
            text="New Round",
            command=self.start_next_round,
            font=("Arial", 10, "bold"),
            bg=COLOR_DARK_GREY,
            fg=COLOR_WHITE,
            activebackground=COLOR_DARK_GREY,
            activeforeground=COLOR_WHITE,
            relief="flat",
            padx=10,
            pady=6,
        )
        self.new_round_button.pack(side="left", padx=(8, 0), fill="x", expand=True)

        self.quit_button = tk.Button(
            button_row,
            text="Quit",
            command=self.root.destroy,
            font=("Arial", 10),
            bg=COLOR_BLACK,
            fg=COLOR_MUTED,
            activebackground=COLOR_BLACK,
            activeforeground=COLOR_WHITE,
            relief="flat",
            padx=8,
            pady=6,
        )
        self.quit_button.pack(side="left", padx=(8, 0), fill="x", expand=True)

    def start_new_round(self) -> None:
        self.min_num = BASE_MIN
        self.max_num = BASE_MAX + (self.round_number - 1) * RANGE_STEP
        self.secret_number = random.randint(self.min_num, self.max_num)
        self.attempts_used = 0
        self.round_active = True

        self.info_label.config(
            text=f"Round {self.round_number}: Guess a number between {self.min_num} and {self.max_num}."
        )
        self._update_attempts_text()
        self._update_score_text()
        self.feedback_label.config(text="")
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.config(state="normal")
        self.guess_button.config(state="normal")
        self.guess_entry.focus_set()

    def _update_attempts_text(self) -> None:
        attempts_left = MAX_ATTEMPTS - self.attempts_used
        self.attempts_label.config(
            text=f"Attempts used: {self.attempts_used}/{MAX_ATTEMPTS}\nAttempts left: {attempts_left}"
        )

    def _update_score_text(self) -> None:
        self.score_label.config(
            text=f"Score: {self.score} | Highest round reached: {self.best_round_reached}"
        )

    def handle_guess(self, event: tk.Event | None = None) -> None:
        if not self.round_active:
            self.feedback_label.config(text="Round finished. Start the next round to continue.")
            return

        user_input = self.guess_entry.get().strip()

        try:
            guess = int(user_input)
        except ValueError:
            self.feedback_label.config(text="Invalid input. Please enter a whole number.")
            return

        if guess < self.min_num or guess > self.max_num:
            self.feedback_label.config(
                text=f"Enter a number between {self.min_num} and {self.max_num}."
            )
            return

        self.attempts_used += 1
        self._update_attempts_text()
        self.guess_entry.delete(0, tk.END)

        if guess > self.secret_number:
            self.feedback_label.config(text="Too high.")
            return
        if guess < self.secret_number:
            self.feedback_label.config(text="Too low.")
            return

        self.feedback_label.config(
            text=f"Correct! You guessed it in {self.attempts_used} attempt(s)."
        )
        self.score += 10
        self.best_round_reached = max(self.best_round_reached, self.round_number)
        self._update_score_text()
        self._finish_round()
        messagebox.showinfo("You won!", "Great job! Click 'New Round' to continue.")

    def submit_guess(self, event: tk.Event | None = None) -> str | None:
        self.handle_guess(event)
        if self.round_active:
            self.check_game_over()
        return "break" if event is not None else None

    def check_game_over(self) -> bool:
        if self.attempts_used < MAX_ATTEMPTS:
            return False

        self.score = max(0, self.score - 3)
        self._update_score_text()
        self._finish_round()
        messagebox.showinfo(
            "Game Over",
            f"The correct number was {self.secret_number}.\n\nClick 'New Round' to try again.",
        )
        return True

    def _finish_round(self) -> None:
        self.round_active = False
        self.guess_entry.config(state="disabled")
        self.guess_button.config(state="disabled")

    def start_next_round(self, event: tk.Event | None = None) -> str | None:
        self.round_number += 1
        self.start_new_round()
        return "break" if event is not None else None

    def quit_game(self, event: tk.Event | None = None) -> str:
        self.root.destroy()
        return "break"

    def _handle_resize(self, event: tk.Event) -> None:
        if event.widget is not self.root:
            return
        # Keep long feedback text readable as the window width changes.
        self.feedback_label.config(wraplength=max(260, event.width - 80))


def main() -> None:
    root = tk.Tk()
    NumberGuessingGameGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
