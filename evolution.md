# Project Evolution: Kivy Memory Game

This file tracks the development plan and progress of the Kivy Memory Game.

## Core Mechanics
- **Game Type:** Memory match.
- **Matching Logic:** Pair an **image** with its corresponding **audio** file.
- **UI Language:** English.

## Development Phases

### Phase 1: Initial Setup (Completed)
- **Goal:** Create the basic Kivy application window.
- **Implementation:**
    - Set up the main `App` class.
    - Display a simple "Jogo da Memória" label.
- **Status:** Done.

### Phase 2: Game Board Creation (Completed)
- **Goal:** Create the visual grid for the game cards.
- **Implementation:**
    - Replaced the initial `Label` with a `GridLayout`.
    - Populated the grid with placeholder `Button` widgets to represent the cards.
- **Status:** Done.

### Phase 3: Game Logic and Card Generation (Completed)
- **Goal:** Structure the game's core logic and generate the card deck based on pairs.
- **Implementation:**
    - Set the application window title to "Memory Game".
    - Created the data structure for card pairs (image/audio).
    - Implemented logic to create, shuffle, and assign a deck of cards for the "Easy" level (6 pairs).
- **Status:** Done.

### Phase 4: Card Interaction (Completed)
- **Goal:** Implement the card flipping mechanism (click to reveal/play).
- **Implementation:**
    - Created a `Card` class inheriting from `Button` to hold state.
    - Cards now start hidden ('?').
    - Implemented `on_card_press` to flip cards and manage a list of up to two selected cards.
- **Status:** Done.

### Phase 5: Matching Logic (Completed)
- **Goal:** Implement the logic to check for matches and non-matches.
- **Implementation:**
    - Used `kivy.clock.Clock` to schedule the check after a 0.5s delay.
    - Implemented `check_match` to compare card values.
    - Matching cards are disabled; non-matching cards are flipped back.
- **Status:** Done.

### Phase 6: Difficulty Levels (Completed)
- **Goal:** Implement the UI and logic to select between Easy (6 pairs), Medium (12 pairs), and Hard (24 pairs).
- **Implementation:**
    - Implemented `kivy.uix.screenmanager` to handle multiple screens.
    - Created a `MenuScreen` with buttons for each difficulty level.
    - `MemoryGrid` now accepts a `difficulty_level` to dynamically adjust pairs and grid size.
- **Status:** Done.

### Phase 7: UI Polish (Completed)
- **Goal:** Add win condition, complete navigation loop, and display game state.
- **Implementation:**
    - Implemented a win condition check in `MemoryGrid`.
    - Created a `Popup` to announce victory.
    - Refactored `GameScreen` to include a status bar with a "Pairs Found" label and a "Back to Menu" button.
    - Moved game instantiation logic from `MenuScreen` to `GameScreen` for better encapsulation.
- **Status:** Completed.

### Phase 8: Sound/Image Loading (Completed)
- **Goal:** Implement the core mechanic of matching images to sounds.
- **Implementation:**
    - Created `images` and `audio` directories.
    - Updated `Card` to use a background image for its back.
    - On flip, image cards display an image, and sound cards play a sound.
    - Logic was added to handle resetting card visuals for non-matches.
- **Status:** Completed.

### Phase 9: Card Animations (Completed)
- **Goal:** Add a smooth card-flipping animation.
- **Implementation:**
    - Used `kivy.animation.Animation` to create a shrink-and-grow effect that simulates a 2.5D flip.
    - The card's content (image/text) changes mid-animation.
- **Status:** Completed.

## Future Enhancements

### Phase 10: Thematic Asset Packs (In Progress)
- **Goal:** Allow users to select from different visual and audio themes.
- **Implementation:**
    - Restructure asset folders to support themes (e.g., `themes/animals/images/`).
    - Add a new `ThemeSelectionScreen` to the beginning of the app flow.
    - Pass the selected `theme` through the game setup process.
    - Dynamically construct asset paths in `MemoryGrid` based on the chosen theme.
- **Status:** In Progress.
