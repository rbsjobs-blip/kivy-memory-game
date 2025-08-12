import random
from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.clock import Clock
from kivy.uix.screenmanager import ScreenManager, Screen

# --- Game Configuration ---
DIFFICULTY = {
    'Easy': {'pairs': 6, 'cols': 4},
    'Medium': {'pairs': 12, 'cols': 6},
    'Hard': {'pairs': 24, 'cols': 8}
}
# Generate a list of possible identifiers for the pairs
PAIR_IDS = [str(i) for i in range(DIFFICULTY['Hard']['pairs'])]


# --- Widgets ---
class Card(Button):
    def __init__(self, value, **kwargs):
        super(Card, self).__init__(**kwargs)
        self.value = value
        self.text = '?'
        self.is_flipped = False

class MemoryGrid(GridLayout):
    def __init__(self, difficulty_level='Easy', **kwargs):
        super(MemoryGrid, self).__init__(**kwargs)
        
        settings = DIFFICULTY[difficulty_level]
        num_pairs = settings['pairs']
        self.cols = settings['cols']
        self.selected_cards = []

        base_pairs = random.sample(PAIR_IDS, num_pairs)
        card_types = ['img', 'snd']
        deck = [f'{kind}_{pair_id}' for pair_id in base_pairs for kind in card_types]
        random.shuffle(deck)

        for card_value in deck:
            card = Card(value=card_value)
            card.bind(on_press=self.on_card_press)
            self.add_widget(card)

    def on_card_press(self, card_instance):
        if card_instance.is_flipped or len(self.selected_cards) >= 2:
            return

        card_instance.text = card_instance.value
        card_instance.is_flipped = True
        self.selected_cards.append(card_instance)

        if len(self.selected_cards) == 2:
            Clock.schedule_once(self.check_match, 0.5)

    def check_match(self, dt):
        card1, card2 = self.selected_cards
        type1, id1 = card1.value.split('_')
        type2, id2 = card2.value.split('_')

        if id1 == id2 and type1 != type2:
            card1.disabled = True
            card2.disabled = True
        else:
            card1.text = '?'
            card1.is_flipped = False
            card2.text = '?'
            card2.is_flipped = False
        
        self.selected_cards = []


# --- Screens ---
class GameScreen(Screen):
    pass

class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super(MenuScreen, self).__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', spacing=20, padding=50)
        for level in DIFFICULTY.keys():
            btn = Button(text=level, font_size='24sp')
            btn.bind(on_press=self.select_difficulty)
            layout.add_widget(btn)
        self.add_widget(layout)

    def select_difficulty(self, instance):
        difficulty = instance.text
        game_screen = self.manager.get_screen('game')
        game_screen.clear_widgets()
        game_screen.add_widget(MemoryGrid(difficulty_level=difficulty))
        self.manager.current = 'game'


# --- App ---
import random
import os
from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.clock import Clock
from kivy.uix.screenmanager import ScreenManager, Screen, NoTransition
from kivy.event import EventDispatcher
from kivy.core.audio import SoundLoader
from kivy.animation import Animation

# --- Game Configuration ---
DIFFICULTY = {
    'Easy': {'pairs': 6, 'cols': 4},
    'Medium': {'pairs': 12, 'cols': 6},
    'Hard': {'pairs': 24, 'cols': 8}
}
PAIR_IDS = [str(i) for i in range(DIFFICULTY['Hard']['pairs'])]

# --- Widgets ---
class Card(Button):
    def __init__(self, value, theme, **kwargs):
        super(Card, self).__init__(**kwargs)
        self.value = value
        self.theme = theme
        self.is_flipped = False
        self.card_back_path = f'themes/{self.theme}/images/card_back.png'
        self.background_normal = self.card_back_path
        self.background_disabled_normal = self.card_back_path
        self.original_width = self.width

    def flip(self):
        anim_shrink = Animation(width=0, duration=0.2)
        anim_grow = Animation(width=self.original_width, duration=0.2)

        def change_content(*args):
            if self.is_flipped:
                self.background_normal = self.card_back_path
                self.text = ''
                self.is_flipped = False
            else:
                card_type, card_id = self.value.split('_')
                if card_type == 'img':
                    self.background_normal = f'themes/{self.theme}/images/{card_id}.png'
                elif card_type == 'snd':
                    self.text = f'Audio {card_id}'
                    sound = SoundLoader.load(f'themes/{self.theme}/audio/{card_id}.wav')
                    if sound:
                        sound.play()
                self.is_flipped = True
            anim_grow.start(self)

        anim_shrink.bind(on_complete=change_content)
        anim_shrink.start(self)

class MemoryGrid(GridLayout, EventDispatcher):
    def __init__(self, theme, difficulty_level, **kwargs):
        super(MemoryGrid, self).__init__(**kwargs)
        self.theme = theme
        self.register_event_type('on_game_won')
        self.register_event_type('on_score_update')
        
        settings = DIFFICULTY[difficulty_level]
        num_pairs = settings['pairs']
        self.cols = settings['cols']
        
        self.selected_cards = []
        self.matched_pairs = 0
        self.total_pairs = num_pairs
        self.game_in_progress = True

        base_pairs = random.sample(PAIR_IDS, num_pairs)
        card_types = ['img', 'snd']
        deck = [f'{kind}_{pair_id}' for pair_id in base_pairs for kind in card_types]
        random.shuffle(deck)

        for card_value in deck:
            card = Card(value=card_value, theme=self.theme)
            card.bind(size=self._update_card_width)
            card.bind(on_press=self.on_card_press)
            self.add_widget(card)

    def _update_card_width(self, instance, value):
        instance.original_width = value[0]

    def on_card_press(self, card_instance):
        if card_instance.is_flipped or len(self.selected_cards) >= 2 or not self.game_in_progress:
            return

        card_instance.flip()
        self.selected_cards.append(card_instance)

        if len(self.selected_cards) == 2:
            self.game_in_progress = False
            Clock.schedule_once(self.check_match, 0.8)

    def check_match(self, dt):
        card1, card2 = self.selected_cards
        type1, id1 = card1.value.split('_')
        type2, id2 = card2.value.split('_')

        if id1 == id2 and type1 != type2:
            card1.disabled = True
            card2.disabled = True
            if type1 == 'img': card1.background_disabled_normal = card1.background_normal
            if type2 == 'img': card2.background_disabled_normal = card2.background_normal

            self.matched_pairs += 1
            self.dispatch('on_score_update', self.matched_pairs, self.total_pairs)
            if self.matched_pairs == self.total_pairs:
                self.dispatch('on_game_won')
        else:
            card1.flip()
            card2.flip()
        
        self.selected_cards = []
        Clock.schedule_once(self.restore_input, 0.5)

    def restore_input(self, dt):
        self.game_in_progress = True

    def on_game_won(self, *args):
        pass

    def on_score_update(self, matched, total):
        pass

# --- Screens ---
class ThemeSelectionScreen(Screen):
    def __init__(self, **kwargs):
        super(ThemeSelectionScreen, self).__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', spacing=20, padding=50)
        layout.add_widget(Label(text="Choose a Theme", font_size='32sp', size_hint_y=0.2))
        
        themes_path = 'themes'
        if os.path.exists(themes_path) and os.path.isdir(themes_path):
            for theme_name in os.listdir(themes_path):
                if os.path.isdir(os.path.join(themes_path, theme_name)):
                    btn = Button(text=theme_name.replace('_', ' ').title(), font_size='24sp')
                    btn.theme_id = theme_name
                    btn.bind(on_press=self.select_theme)
                    layout.add_widget(btn)
        else:
            layout.add_widget(Label(text="'themes' directory not found."))

        self.add_widget(layout)

    def select_theme(self, instance):
        self.manager.current_theme = instance.theme_id
        self.manager.current = 'difficulty_menu'

class DifficultyMenuScreen(Screen):
    def on_enter(self, *args):
        self.clear_widgets()
        layout = BoxLayout(orientation='vertical', spacing=20, padding=50)
        layout.add_widget(Label(text=f"Theme: {self.manager.current_theme.replace('_', ' ').title()}", font_size='24sp', size_hint_y=0.2))
        layout.add_widget(Label(text="Choose Difficulty", font_size='32sp', size_hint_y=0.2))
        
        for level in DIFFICULTY.keys():
            btn = Button(text=level, font_size='24sp')
            btn.bind(on_press=self.select_difficulty)
            layout.add_widget(btn)
        self.add_widget(layout)

    def select_difficulty(self, instance):
        game_screen = self.manager.get_screen('game')
        game_screen.start_game(theme=self.manager.current_theme, difficulty=instance.text)
        self.manager.current = 'game'

class GameScreen(Screen):
    def start_game(self, theme, difficulty):
        self.clear_widgets()
        main_layout = BoxLayout(orientation='vertical')
        self.grid = MemoryGrid(theme=theme, difficulty_level=difficulty)
        self.grid.bind(on_game_won=self.show_win_popup)
        self.grid.bind(on_score_update=self.update_status_bar)
        main_layout.add_widget(self.grid)

        status_bar = BoxLayout(size_hint_y=0.1, spacing=10, padding=10)
        self.status_label = Label(text=f"Pairs Found: 0 / {self.grid.total_pairs}")
        status_bar.add_widget(self.status_label)
        back_button = Button(text='Back to Menu')
        back_button.bind(on_press=self.go_to_menu)
        status_bar.add_widget(back_button)
        main_layout.add_widget(status_bar)
        self.add_widget(main_layout)

    def update_status_bar(self, instance, matched, total):
        self.status_label.text = f"Pairs Found: {matched} / {total}"

    def show_win_popup(self, instance):
        popup_layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        win_label = Label(text="You Win!", font_size='32sp')
        menu_button = Button(text="Return to Menu", size_hint_y=None, height=50)
        popup_layout.add_widget(win_label)
        popup_layout.add_widget(menu_button)
        popup = Popup(title='Congratulations!', content=popup_layout, size_hint=(0.6, 0.4), auto_dismiss=False)
        menu_button.bind(on_press=lambda *args: self.go_to_menu(instance, popup))
        popup.open()

    def go_to_menu(self, instance, popup=None):
        if popup:
            popup.dismiss()
        self.manager.current = 'theme_selection'

# --- App ---
class MemoryGameApp(App):
    def build(self):
        self.title = 'Memory Game'
        sm = ScreenManager(transition=NoTransition())
        sm.current_theme = '' # To store the selected theme
        sm.add_widget(ThemeSelectionScreen(name='theme_selection'))
        sm.add_widget(DifficultyMenuScreen(name='difficulty_menu'))
        sm.add_widget(GameScreen(name='game'))
        return sm

if __name__ == '__main__':
    MemoryGameApp().run()
